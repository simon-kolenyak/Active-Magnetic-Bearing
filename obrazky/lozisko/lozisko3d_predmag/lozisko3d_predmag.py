"""Vektorovy 3D obrazek radialniho loziska s ridicim i predmagnetizacnim vinutim
-> lozisko3d_predmag.pdf + lozisko3d_predmag.tex

Varianta ../lozisko3d/lozisko3d.py: stejne rozmery, kamera i styl, navic vyrezy po obvodu
statoru (tvar viz lozisko_vysec) a 6 predmagnetizacnich civek na jhu. Skripty jsou samostatne,
zmena rozmeru nebo pohledu se musi udelat v obou.

Instalace:  pip install numpy scipy networkx shapely trimesh mapbox_earcut pycairo
Spusteni:   python lozisko3d_predmag.py   (trva 3-4 minuty)
Potom:      python nastroje/sestav.py     (z korene repa; doplni hlavicku, nahledy, README)

Postup: 2D prurez -> vytazeni do 3D -> promitnuti -> odriznuti zakrytych casti -> PDF
  lozisko3d_predmag.pdf  samotne lozisko (vektorove; oble plochy maji plynuly prechod jasu)
  lozisko3d_predmag.tex  obalka pro LaTeX: vlozi PDF a pres nej nakresli popisky v TikZu
                         (pismo dokumentu, \\sekmeritko, volby popisku). Rucne neupravovat.
"""
import hashlib
from pathlib import Path

import cairo
import numpy as np
import trimesh
import shapely
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import linemerge, unary_union
from shapely.strtree import STRtree

# ============================ NASTAVENI ============================
ZDE = Path(__file__).resolve().parent
SOUBOR_PDF = ZDE / "lozisko3d_predmag.pdf"
SOUBOR_TEX = ZDE / "lozisko3d_predmag.tex"
VYSKA_CM = 7.2                      # vyska loziska pri \sekmeritko{1}

# rozmery [mm]
Q = 12                              # pocet drazek
Ri, Rso, lef = 42.8, 108.9, 47.5    # vrtani statoru, vnejsi polomer, delka
Bs0, Bs1, Bs2 = 5, 10.5, 25.5       # sirky drazky
Hs0, Hs1, Hs2, Rs = 2, 2, 28, 10    # vysky drazky, zaobleni dna
Rr = 41.2                           # rotor (skutecne 42,5; mezera je zvetsena)
Rh, Lh = 26, 62                     # polomer hridele, presah od stredu na kazdou stranu
CIVKA_R0, CIVKA_V = 54, 21          # civka: vnitrni polomer, radialni vyska
CIVKA_W, CIVKA_T = 7.4, 5.2         # civka: polovina sirky otvoru, tloustka

PREDMAG_R0, PREDMAG_R1 = 83.2, 100.6   # predmagnetizacni civka na jhu: otvor od-do polomeru
PREDMAG_W, PREDMAG_T = 8, 5         # predmagnetizacni civka: polovina tecne sirky, tloustka

# barvy modelu (v PDF pevne; menit zde a skript spustit znovu)
B_STATOR, B_CIVKA, B_PREDMAG, B_ROTOR, B_HRIDEL = "#c3cfda", "#e39a5f", "#7dbb8e", "#8dbbe0", "#f7f8f9"
B_HRANA, T_HRANA = (.15, .17, .19), .35      # barva a tloustka obrysu [pt]

# pohled a svetlo
KAMERA, CIL = np.array([270, 150, 460.]), np.array([0, 0, 10.])
SVETLO = (.35, .55, .76)            # vpravo, nahoru, ke kamere
STIN, ROZSAH = .66, .37             # zakladni jas a vliv svetla
UHEL_HRANY = 32                     # od jakeho zlomu [deg] se kresli hrana; mensi zlomy = plynula plocha

# popisky: (promenna s textem, vychozi text, bod na modelu, strana, vyska textu 0..1)
#   bod: (polomer [mm], uhel [deg], z [mm]) ve valcovych souradnicich; predni celo z = lef/2
POPISKY = [
    ("lozTxtStator", "stator",           (Rso, 47, 0),                                        "R", .86),
    ("lozTxtVinuti", "řídicí vinutí",    (CIVKA_R0 + CIVKA_V / 2, 15, lef/2 + 1.2 + CIVKA_T), "R", .56),
    ("lozTxtPredmag", "předmag. vinutí", ((PREDMAG_R0 + PREDMAG_R1) / 2, 0, lef/2 + 1.2 + PREDMAG_T), "R", .30),
    ("lozTxtRotor",  "rotor",            ((Rh + Rr) / 2, 118, lef / 2),                       "L", .72),
    ("lozTxtHridel", "hřídel",           (0, 0, Lh),                                          "L", .32),
]
ODSAZENI_CM = .9                    # vodorovna mezera mezi loziskem a popisky
# ===================================================================


def geoms(g):
    return list(g.geoms) if hasattr(g, "geoms") else [g]


def sjednot(tvary):
    """Sjednoceni ploch se zaokrouhlenim na mrizku 1e-6 mm. Bez ni unary_union u kousku
    s temer shodnymi hranami obcas nektery kousek ztrati (v obrazku by zbyl bily prouzek)."""
    return shapely.union_all([g for t in tvary for g in geoms(t) if g.geom_type == "Polygon"],
                             grid_size=1e-6)


# ---------------------------- geometrie ----------------------------
def mezikruzi(ro, ri):
    return Point(0, 0).buffer(ro, 180).difference(Point(0, 0).buffer(ri, 180))


def vytazeni(p, h):
    """extrude_polygon, ktere nevyrobi falesne steny. Triangulace tvaru s otvorem spojuje
    otvor s obrysem pomocnym mustkem a trimesh podel nej obcas vytahne stenu uvnitr materialu
    (kreslila by se jako cara napric celem). Pak se tvar rozrizne na casti bez otvoru,
    vytahnou se zvlast a spolecne plochy rezu se odstrani."""
    p = shapely.remove_repeated_points(p, 1e-6)
    m = trimesh.creation.extrude_polygon(p, h)
    m.merge_vertices()
    if m.is_watertight or not p.interiors:
        return m
    x0, y0, x1, y1 = p.bounds
    yc = p.interiors[0].centroid.y
    kusy = [k for pol in (box(x0 - 1, yc, x1 + 1, y1 + 1), box(x0 - 1, y0 - 1, x1 + 1, yc))
            for k in geoms(p.intersection(pol)) if k.geom_type == "Polygon" and k.area > 1e-9]
    m = trimesh.util.concatenate([vytazeni(k, h) for k in kusy])
    m.merge_vertices()
    rez = np.all(np.abs(m.vertices[m.faces][:, :, 1] - yc) < 1e-9, axis=1)   # steny v rovine rezu
    m.update_faces(~rez)
    m.remove_unreferenced_vertices()
    return m


def vytahni(tvar, z0, z1):
    casti = []
    for p in geoms(tvar):
        m = vytazeni(p, z1 - z0)
        m.apply_translation([0, 0, z0])
        casti.append(m)
    return trimesh.util.concatenate(casti)


def drazka():                       # osa drazky smeruje nahoru
    y0, y1 = Ri - 1, Ri + Hs0
    y2 = y1 + Hs1
    y3 = y2 + Hs2
    xc = Bs2 / 2 - Rs
    return unary_union([
        Polygon([(-Bs0/2, y0), (-Bs0/2, y1), (-Bs1/2, y2), (-Bs2/2, y3),
                 (Bs2/2, y3), (Bs1/2, y2), (Bs0/2, y1), (Bs0/2, y0)]),
        box(-xc, y3 - .1, xc, y3 + Rs),
        Point(-xc, y3).buffer(Rs, 32), Point(xc, y3).buffer(Rs, 32)])


def civka(uhel):                    # obdelnikovy prstenec kolem zubu
    z = lef / 2 + 1.2
    otvor = box(-CIVKA_W, -z, CIVKA_W, z)
    m = vytazeni(otvor.buffer(CIVKA_T, 16).difference(otvor), CIVKA_V)
    m.apply_transform(np.array([[1, 0, 0, 0], [0, 0, 1, CIVKA_R0], [0, -1, 0, 0], [0, 0, 0, 1.]]))
    m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(uhel - 90), [0, 0, 1]))
    return m


def predmag_civka(uhel):            # obdelnikovy prstenec kolem jha, osa civky tecne
    z = lef / 2 + 1.2
    otvor = box(PREDMAG_R0, -z, PREDMAG_R1, z)
    m = vytazeni(otvor.buffer(PREDMAG_T, 16).difference(otvor), 2 * PREDMAG_W)
    m.apply_transform(np.array([[1, 0, 0, 0], [0, 0, -1, PREDMAG_W], [0, 1, 0, 0], [0, 0, 0, 1.]]))
    m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(uhel), [0, 0, 1]))
    return m


def sestava():
    krok = 360 / Q
    drazky = unary_union([affinity.rotate(drazka(), krok * k, origin=(0, 0)) for k in range(Q)])
    xc = Bs2 / 2 - Rs                    # vnejsi vyrezy (viz lozisko_vysec): hloubka a zaobleni Rs, sirka Bs2
    vyrez = unary_union([box(-xc, Rso - Rs, xc, Rso + 9), box(-Bs2/2, Rso, Bs2/2, Rso + 9),
                         Point(-xc, Rso).buffer(Rs, 32), Point(xc, Rso).buffer(Rs, 32)])
    drazky = unary_union([drazky] + [affinity.rotate(vyrez, krok * k, origin=(0, 0)) for k in range(Q)])
    dily = [(vytahni(mezikruzi(Rso, Ri).difference(drazky), -lef/2, lef/2), B_STATOR)]
    dily += [(civka(90 + krok * (k + .5)), B_CIVKA) for k in range(Q)]
    dily += [(predmag_civka(60 * k), B_PREDMAG) for k in range(6)]
    dily.append((vytahni(mezikruzi(Rr, Rh), -lef/2, lef/2), B_ROTOR))
    dily.append((vytahni(Point(0, 0).buffer(Rh, 120), -Lh, Lh), B_HRIDEL))
    return dily


# ---------------------------- promitnuti ---------------------------
def kamera():
    d = (KAMERA - CIL) / np.linalg.norm(KAMERA - CIL)
    r = np.cross([0, 1, 0], d)
    r /= np.linalg.norm(r)
    return np.array([r, np.cross(d, r), d])     # x, y na papire, hloubka (vetsi = bliz)


def promitni(dily, P):
    """Plochy: (tvar, rovina, rgb, jas, normala, plynula_skupina). Plynula skupina = sousedni
    rovinne plochy se zlomem mensim nez UHEL_HRANY (oble casti) -> kresli se jednim gradientem."""
    sv = np.array(SVETLO) / np.linalg.norm(SVETLO)
    plochy, hrany = [], []
    for di, (t, barva) in enumerate(dily):
        t.merge_vertices()
        trimesh.repair.fix_normals(t)
        V, N = (t.vertices - CIL) @ P.T, t.face_normals @ P.T
        rgb = np.array([int(barva[i:i+2], 16) / 255 for i in (1, 3, 5)])
        skupina = -np.ones(len(t.faces), int)
        for k, f in enumerate(t.facets):     # trojuhelniky v jedne rovine patri k sobe
            skupina[f] = k
        zbyle = np.where(skupina < 0)[0]
        skupina[zbyle] = len(t.facets) + np.arange(len(zbyle))
        videt = N[:, 2] > 1e-6
        # plynule skupiny: union-find pres hrany s malym zlomem (obe strany viditelne)
        rodic = {}
        def koren(a):
            while rodic.get(a, a) != a:
                a = rodic[a]
            return a
        for (i, j), uhel in zip(t.face_adjacency, t.face_adjacency_angles):
            if videt[i] and videt[j] and skupina[i] != skupina[j] and uhel < np.radians(UHEL_HRANY):
                a, b = koren(skupina[i]), koren(skupina[j])
                if a != b:
                    rodic[a] = b
        poradi = np.argsort(skupina, kind="stable")
        for idx in np.split(poradi, np.unique(skupina[poradi], return_index=True)[1][1:]):
            n = N[idx[0]]
            if n[2] < 1e-6:                  # odvracena plocha
                continue
            tr = [Polygon(V[t.faces[i]][:, :2]) for i in idx]
            tr = [q for q in tr if q.area > 1e-9]
            if not tr:
                continue
            v = V[t.faces[idx[0]][0]]        # rovina: hloubka = a x + b y + c
            a, b = -n[0] / n[2], -n[1] / n[2]
            jas = min(1, STIN + ROZSAH * max(0, n @ sv))
            plochy.append((unary_union(tr).buffer(0), (a, b, v[2] - a*v[0] - b*v[1]),
                           rgb, jas, n, (di, koren(skupina[idx[0]]))))
        for (i, j), e, uhel in zip(t.face_adjacency, t.face_adjacency_edges, t.face_adjacency_angles):
            obrys = videt[i] != videt[j]
            if (videt[i] or videt[j]) and (obrys or uhel > np.radians(UHEL_HRANY)):
                hrany.append((V[e[0]], V[e[1]]))
    return plochy, hrany


# ---------------------------- viditelnost --------------------------
def polorovina(a, b, c, B=1e4):
    """Oblast papiru, kde a x + b y + c > 0 (None = nikde)."""
    g = np.hypot(a, b)
    if g < 1e-12 or abs(c) > g * 2e3:
        return box(-B, -B, B, B) if c > 0 else None
    n = np.array([a, b]) / g
    t, p = np.array([-n[1], n[0]]), -n * c / g
    return Polygon([p + B*t, p - B*t, p - B*t + B*n, p + B*t + B*n])


def viditelne(plochy, hrany):
    tvary = [p[0] for p in plochy]
    strom = STRtree(tvary)

    def zakryti(tvar, rovina, eps, vynech=-1):
        ven = []
        for j in strom.query(tvar):
            if j == vynech:
                continue
            q = plochy[j][1]
            h = polorovina(q[0] - rovina[0], q[1] - rovina[1], q[2] - rovina[2] - eps)
            if h is not None:
                kus = tvary[j].intersection(h)
                if kus.area > 1e-7:
                    ven.append(kus)
        return sjednot(ven) if ven else None

    vp, vh = [], []
    for i, (p, rov, *_) in enumerate(plochy):
        z = zakryti(p, rov, 1e-4, i)
        w = p if z is None else p.difference(z)
        if w.area > 1e-5:
            s = w.representative_point()
            tenka = w.buffer(-.03).is_empty
            vp.append((w, i, (not tenka, rov[0]*s.x + rov[1]*s.y + rov[2])))
    for a, b in hrany:
        e = (b - a)[:2]
        if np.hypot(*e) < 1e-6:
            continue
        sklon = (b[2] - a[2]) / (e @ e) * e
        cara = LineString([a[:2], b[:2]])
        z = zakryti(cara, (sklon[0], sklon[1], a[2] - sklon @ a[:2]), 2e-2)
        w = cara if z is None else cara.difference(z.buffer(-1e-3))
        vh += [g for g in geoms(w) if g.geom_type == "LineString" and g.length > 1e-3]
    vp.sort(key=lambda v: v[2])
    return vp, [g for g in geoms(linemerge(vh)) if g.length > .6]


# ---------------------------- plynule plochy -----------------------
def kresby(plochy, vp):
    """Viditelne kusy -> seznam kreseb (tvar, rgb, jas, gradient) v poradi kresleni.
    Kusy jedne oble plochy dostanou spolecny gradient (smer, [(s, jas), ...]) v souradnicich
    papiru, takze na sebe plynule navazuji; ostatni maji gradient None (jedna barva)."""
    skup = {}
    for _, i, _ in vp:
        skup.setdefault(plochy[i][5], set()).add(i)
    grad = {}
    for klic, idx in skup.items():
        idx = sorted(idx)
        if len(idx) < 2:
            continue
        # osa oble plochy = kolmice ke vsem normalam; jas se meni kolmo na jeji prumet
        a2 = np.linalg.svd(np.array([plochy[i][4] for i in idx]))[2][-1][:2]
        if np.hypot(*a2) < 1e-6:
            continue
        g = np.array([-a2[1], a2[0]]) / np.hypot(*a2)
        rozsah = []
        for i in idx:
            xy = np.vstack([np.asarray(q.exterior.coords) for q in geoms(plochy[i][0])])
            sp = xy @ g
            rozsah.append((sp.min(), sp.max(), plochy[i][3]))
        rozsah.sort(key=lambda r: (r[0] + r[1]) / 2)
        # jas na hranici dvou plosek = prumer (jako hladke stinovani), uvnitr plosky linearne
        zast = [(rozsah[0][0], rozsah[0][2])]
        for (a0, a1, ja), (b0, b1, jb) in zip(rozsah, rozsah[1:]):
            zast.append((max((a1 + b0) / 2, zast[-1][0]), (ja + jb) / 2))
        zast.append((max(rozsah[-1][1], zast[-1][0]), rozsah[-1][2]))
        if zast[-1][0] - zast[0][0] > 1e-9:
            grad[klic] = (g, zast)
    return [(w, plochy[i][2], plochy[i][3], grad.get(plochy[i][5])) for w, i, _ in vp]


# ---------------------------- zapis --------------------------------
def meze(plochy):
    m = np.array([p[0].bounds for p in plochy])
    return m[:, :2].min(0) - .95, m[:, 2:].max(0) + .95


def uloz_pdf(plochy, vp, vh):
    (x0, y0), (x1, y1) = meze(plochy)
    H = VYSKA_CM / 2.54 * 72
    s = H / (y1 - y0)
    pdf = cairo.PDFSurface(str(SOUBOR_PDF), (x1 - x0) * s, H)
    c = cairo.Context(pdf)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    P = lambda x, y: ((x - x0) * s, (y1 - y) * s)

    def cesta(body):
        c.move_to(*P(*body[0]))
        for x, y in body[1:]:
            c.line_to(*P(x, y))

    def obrys_tvaru(tvar):
        c.new_path()
        for g in geoms(tvar):
            if g.geom_type == "Polygon":
                for k in [g.exterior, *g.interiors]:
                    cesta(list(k.coords)[:-1])
                    c.close_path()

    kr = kresby(plochy, vp)
    posledni = {id(gr): n for n, (_, _, _, gr) in enumerate(kr) if gr is not None}
    for n, (tvar, rgb, jas, grad) in enumerate(kr):
        if grad is None:
            obrys_tvaru(tvar)
            c.set_source_rgb(*np.minimum(1, rgb * jas))
            c.fill_preserve()
            c.set_line_width(.12)            # zakryje svetle spary mezi prouzky
            c.stroke()
            continue
        if posledni[id(grad)] != n:          # oblou plochu kreslit az s jejim poslednim kusem,
            continue                         # aby prekryla prosvitajici prouzky za ni
        smer, zast = grad
        zs, zj = np.array([z[0] for z in zast]), np.array([z[1] for z in zast])
        cleny = [t for t, _, _, gr in kr if gr is grad]
        # 1) spary: obrys kazdeho kusu jednou barvou (jas uprostred kusu)
        for t in cleny:
            sp = np.vstack([np.asarray(q.exterior.coords) for q in geoms(t)]) @ smer
            obrys_tvaru(t)
            c.set_source_rgb(*np.minimum(1, rgb * np.interp((sp.min() + sp.max()) / 2, zs, zj)))
            c.set_line_width(.12)
            c.stroke()
        # 2) cela obla plocha jednim gradientem
        cela = sjednot(cleny)
        chybi = sum(t.area for t in cleny) - cela.area
        if abs(chybi) > .05:                 # [mm2] pojistka: pri slouceni se nesmi nic ztratit
            print(f"POZOR: pri slouceni oble plochy se zmenila plocha o {-chybi:.2f} mm2")
        obrys_tvaru(cela)
        s0, s1 = zs[0], zs[-1]
        vzor = cairo.LinearGradient(*P(*(smer * s0)), *P(*(smer * s1)))
        for sv, js in zast:
            vzor.add_color_stop_rgb((sv - s0) / (s1 - s0), *np.minimum(1, rgb * js))
        c.set_source(vzor)
        c.fill()
    c.set_source_rgb(*B_HRANA)
    c.set_line_width(T_HRANA)
    for g in vh:
        cesta(list(g.coords))
        c.stroke()
    pdf.finish()


def otisk():
    """Otisk tohoto skriptu; podle nej GitHub pozna, jestli je treba model prepocitat."""
    return hashlib.sha256(Path(__file__).read_bytes().replace(b"\r", b"")).hexdigest()[:12]


def rad(kod, popis):
    return kod.ljust(52) + popis


def uloz_tex(plochy, P):
    (x0, y0), (x1, y1) = meze(plochy)
    s = VYSKA_CM / (y1 - y0)
    sirka = (x1 - x0) * s
    r = ["\\begingroup",
         "\\ifcsname tikz@library@calc@loaded\\endcsname\\ifcsname tikz@library@arrows.meta@loaded\\endcsname"
         "\\else\\def\\obrChybi{}\\fi\\else\\def\\obrChybi{}\\fi",
         "\\ifdefined\\obrChybi\\errmessage{Obrazek potrebuje v preambuli: \\string\\usetikzlibrary{arrows.meta,calc}}"
         "\\endgroup\\expandafter\\endinput\\fi",
         "\\providecommand*\\obrBarva[2]{\\ifcsname\\string\\color@#1\\endcsname\\else\\colorlet{#1}{#2}\\fi}%",
         "% --- barvy: \\obrBarva{jmeno}{vychozi}; zmena viz hlavicka (barvy loziska jsou v lozisko3d_predmag.py)",
         rad("\\obrBarva{obrCara}{black}%", "popisky a odkazove cary"),
         "\\catcode45=12\\relax%",
         rad("\\providecommand{\\sekmeritko}{1}%", "meritko geometrie (pismo a tloustky car se nemeni)"),
         rad("\\providecommand{\\lozPopisky}{1}%", "popisky: 1 = zobrazit, 0 = skryt")]
    for prom, text, *_ in POPISKY:
        r.append(rad("\\providecommand{\\" + prom + "}{" + text + "}%", "text popisku"))
    r += ["% vygenerovano skriptem lozisko3d_predmag.py -- rucne neupravovat",
          f"% otisk skriptu: {otisk()}",
          "% lozisko samotne je vektorove lozisko3d_predmag.pdf; hleda se ve slozce tohoto souboru",
          "\\ifdefined\\CurrentFilePath\\edef\\lozDir{\\ifx\\CurrentFilePath\\empty\\else\\CurrentFilePath/\\fi}"
          "\\else\\def\\lozDir{}\\fi",
          "\\begin{tikzpicture}[color=obrCara, x=\\sekmeritko cm, y=\\sekmeritko cm,",
          "    popis/.style={font=\\small, inner sep=2pt},",
          "    odkaz/.style={line width=0.4pt, obrCara}]",
          f"  \\node[anchor=south west, inner sep=0pt] at (0,0) {{\\includegraphics[scale=\\sekmeritko]{{\\lozDir lozisko3d_predmag.pdf}}}};",
          f"  \\path (0,0) rectangle ({sirka:.3f},{VYSKA_CM:.3f});",
          "\\ifnum\\lozPopisky=1"]
    for prom, _, (rr, uhel, z), strana, vyska in POPISKY:
        p3 = np.array([rr * np.cos(np.radians(uhel)), rr * np.sin(np.radians(uhel)), z])
        x, y = ((p3 - CIL) @ P.T)[:2]
        bx, by = (x - x0) * s, (y - y0) * s
        tx = -ODSAZENI_CM if strana == "L" else sirka + ODSAZENI_CM
        kotva = "east" if strana == "L" else "west"
        r.append(f"  \\node[popis, anchor={kotva}] (t{prom}) at ({tx:.3f},{vyska * VYSKA_CM:.3f}) {{\\{prom}}};")
        r.append(f"  \\draw[odkaz] (t{prom}.{kotva}) -- ({bx:.3f},{by:.3f});")
        r.append(f"  \\fill ({bx:.3f},{by:.3f}) circle (1.1pt);")
    # symetricke okraje: stred obrazku = stred loziska, i kdyz jsou popisky na stranach ruzne siroke
    r += ["  \\path let \\p1=(current bounding box.south west), \\p2=(current bounding box.north east),",
          f"    \\p3=({sirka / 2:.3f},0), \\n1={{max(\\x3-\\x1,\\x2-\\x3)}} in (\\x3-\\n1,\\y1) (\\x3+\\n1,\\y2);",
          "\\fi", "\\end{tikzpicture}%", "\\endgroup", ""]
    SOUBOR_TEX.write_text("\n".join(r), encoding="utf-8")


if __name__ == "__main__":
    P = kamera()
    plochy, hrany = promitni(sestava(), P)
    vp, vh = viditelne(plochy, hrany)
    uloz_pdf(plochy, vp, vh)
    uloz_tex(plochy, P)
    print(f"Hotovo: {SOUBOR_PDF.name} + {SOUBOR_TEX.name}, {len(vp)} ploch, {len(vh)} car")
