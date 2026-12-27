#!/usr/bin/env python3
"""Sestaveni repozitare: hlavicky obrazku, ukazky, nahledy, README a barvy.tex.

Pouziti (z korene repozitare):
    python3 nastroje/sestav.py            # vse
    python3 nastroje/sestav.py --kontrola # jen prelozi vsechny ukazky (CI)
    python3 nastroje/sestav.py --bez-nahledu

Potrebuje: pdflatex (TikZ, babel-czech), pdftoppm (poppler).
"""
import argparse, re, shutil, subprocess, sys, tempfile, textwrap, unicodedata
from pathlib import Path

KOREN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from katalog import KATEGORIE, SKUPINY, POPISY_BAREV, POPISY_MODELU, POPISY_VOLEB  # noqa: E402

OBR = KOREN / 'obrazky'
DPI_NAHLED = 200
DPI_MERITKA = 130
PREAMBULE_MIN = '\\usepackage{tikz}\n\\usetikzlibrary{arrows.meta,calc}'
CARA = '% ' + '=' * 76
CARA2 = '% ' + '-' * 76


# ---------------------------------------------------------------- pomocne
def ascii(s):
    s = s.replace('–', '-').replace('—', '-')
    s = unicodedata.normalize('NFKD', s)
    return ''.join(c for c in s if not unicodedata.combining(c)).encode('ascii', 'ignore').decode()


def bez_tex(s):
    """Popis pro komentar v .tex (ASCII, bez $ a \\verb)."""
    s = re.sub(r'\\verb\|([^|]*)\|', r'\1', s)
    s = s.replace('$', '')
    s = re.sub(r'\\(varphi|beta|delta|Phi)', r'\1', s)
    return ascii(s)


def md(s):
    """Popis pro README (GitHub umi $...$)."""
    return re.sub(r'\\verb\|([^|]*)\|', r'`\1`', s)


VYCHOZI_MERITKA = [(0.6, {}), (0.8, {}), (1.0, {})]


def _doplnit_katalog():
    """Obrazky, ktere lezi v obrazky/<kat>/<jmeno>/<jmeno>.tex, ale chybi v katalogu,
    se pridaji automaticky (nazev = jmeno souboru). Chybejici kategorie se zalozi."""
    znam = {(k['slozka'], j) for k in KATEGORIE for j, _, _ in k['obrazky']}
    podle = {k['slozka']: k for k in KATEGORIE}
    nove = []
    for f in sorted(OBR.glob('*/*/*.tex')):
        kat, jmeno = f.parent.parent.name, f.parent.name
        if f.stem != jmeno or (kat, jmeno) in znam:
            continue
        if kat not in podle:
            podle[kat] = {'slozka': kat, 'nazev': kat.replace('_', ' ').capitalize(), 'popis': '',
                          'obrazky': [], 'meritka': VYCHOZI_MERITKA, 'doporucene': 2}
            KATEGORIE.append(podle[kat])
        pekne = jmeno.replace('_', ' ')
        podle[kat]['obrazky'].append((jmeno, pekne[:1].upper() + pekne[1:], ''))
        nove.append(f'{kat}/{jmeno}')
    for n in nove:
        print(f'POZNAMKA: {n} neni v nastroje/katalog.py -> pouzit vychozi nazev; '
              f'pro hezci nazev a popis ho tam doplnte.')


def polozky():
    for kat in KATEGORIE:
        vyj = kat.get('vyjimky', {})
        for jmeno, nazev, popis in kat['obrazky']:
            v = vyj.get(jmeno, {})
            yield {
                'kat': kat, 'jmeno': jmeno, 'nazev': nazev, 'popis': popis,
                'meritka': v.get('meritka', kat['meritka']),
                'doporucene': v.get('doporucene', kat['doporucene']),
                'slozka': OBR / kat['slozka'] / jmeno,
                'soubor': OBR / kat['slozka'] / jmeno / f'{jmeno}.tex',
            }


GENEROVANE = {'nahled.png', 'meritka.png', 'ukazka.tex', 'ukazka.pdf', 'README.md'}


def prilohy(p):
    """Soubory, ktere obrazek potrebuje vedle sveho .tex (napr. vektorove PDF)."""
    return sorted(f.name for f in p['slozka'].iterdir()
                  if f.is_file() and f.name not in GENEROVANE and f != p['soubor']
                  and f.suffix not in ('.py', '.aux', '.log'))


def telo(path):
    radky = path.read_text(encoding='utf-8').splitlines(keepends=True)
    i = 0
    while i < len(radky) and radky[i].lstrip().startswith('%'):
        i += 1
    return ''.join(radky[i:])


def barvy_z(text):
    out = []
    for m in re.finditer(r'^\\obrBarva(HTML)?\{(\w+)\}\{([^}]*)\}%\s*(.*)$', text, re.M):
        html, jmeno, vych, popis = m.groups()
        out.append((jmeno, ('HTML:' if html else '') + vych, popis.strip()))
    return out


def barvy_modelu(p):
    """Barvy 3D modelu ze skriptu <jmeno>.py (radky B_NECO, ... = "#rrggbb", ...). V PDF jsou
    pevne, z LaTeXu menit nejdou. -> [(promenna, 'RRGGBB', popis)]"""
    skript = p['soubor'].with_suffix('.py')
    out = []
    if skript.exists():
        for m in re.finditer(r'^(B_\w+(?:\s*,\s*B_\w+)*)\s*=\s*("#[^#\n]*(?:#[^#\n]*)*)$',
                             skript.read_text(encoding='utf-8'), re.M):
            jmena = re.findall(r'B_\w+', m.group(1))
            hexy = re.findall(r'"#([0-9a-fA-F]{6})"', m.group(2))
            if len(jmena) == len(hexy):
                out += [(j, h.upper(), POPISY_MODELU.get(j, j[2:].lower())) for j, h in zip(jmena, hexy)]
    return out


def volby_z(text):
    out = []
    for m in re.finditer(r'^\\providecommand\{\\(\w+)\}\{([^{}]*)\}%\s*(\S.*)$', text, re.M):
        out.append(m.groups())
    return out


def fmt_barva(v):
    return f'{{HTML}}{{{v[5:]}}}' if v.startswith('HTML:') else v


def cz_b(jmeno, popis):
    return POPISY_BAREV.get(jmeno, popis)


def cz_v(jmeno, popis):
    return POPISY_VOLEB.get(jmeno, popis)


def fmt_md(v):
    return f'HTML {v[5:]}' if v.startswith('HTML:') else v


def defs(volby):
    return ''.join(f'\\def\\{k}{{{v}}}' for k, v in volby.items())


def fmt_m(m):
    return f'{m:g}'


# Bez casu, nahodneho ID a cest v PDF: stejny vstup da pokazde stejny soubor, takze git
# ukaze jen obrazky, ktere se opravdu zmenily.
BEZ_CASU = '\\pdfinfoomitdate=1 \\pdftrailerid{}\\pdfsuppressptexinfo=-1 '


def preloz(tex, adresar, jmeno='doc'):
    (adresar / f'{jmeno}.tex').write_text(tex, encoding='utf-8')
    for _ in range(1):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', f'{jmeno}.tex'],
                           cwd=adresar, capture_output=True, text=True, encoding='latin-1')
    if r.returncode != 0:
        log = (adresar / f'{jmeno}.log').read_text(encoding='latin-1')
        chyba = '\n'.join(l for l in log.splitlines() if l.startswith('!'))[:800]
        raise RuntimeError(f'pdflatex selhal ({adresar / jmeno}.tex):\n{chyba}')
    return adresar / f'{jmeno}.pdf'


def png(pdf, cil, dpi):
    tmp = pdf.with_name(pdf.stem + '_png')
    subprocess.run(['pdftoppm', '-r', str(dpi), '-png', '-singlefile', pdf.name, tmp.name], check=True, cwd=pdf.parent)
    shutil.copy(tmp.with_suffix('.png'), cil)


DOC = r'''\documentclass[border=3mm]{standalone}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[czech]{babel}
%s
\begin{document}
%s
\end{document}
'''


# ---------------------------------------------------------------- hlavicky
def hlavicka(p):
    t = telo(p['soubor'])
    j = p['jmeno']
    r = [CARA, f'%  {ascii(p["nazev"])}']
    for l in textwrap.wrap(bez_tex(p['popis']), 74):
        r.append(f'%  {l}')
    r += [CARA2,
          ('%  POUZITI  (zkopirujte tento soubor a ' + ', '.join(prilohy(p)) + ' vedle sveho .tex)'
           if prilohy(p) else '%  POUZITI  (staci zkopirovat tento soubor vedle sveho .tex)'),
          '%    Preambule:  \\usepackage{tikz}',
          '%                \\usetikzlibrary{arrows.meta,calc}',
          '%    Text:       \\begin{figure}[htbp]',
          '%                  \\centering',
          f'%                  \\input{{{j}}}      % ve slozce: \\input{{obrazky/{j}}}',
          '%                  \\caption{...}',
          '%                \\end{figure}',
          CARA2,
          '%  VOLBY  (\\def pred \\input; uvnitr figure plati jen pro tento obrazek)']
    for k, v, popis in volby_z(t):
        d = '\\def\\' + k + '{' + v + '}'
        r.append(f'%    {d:<34}{popis}' if len(d) < 34 else f'%    {d} {popis}')
    doporuc = p['meritka'][p['doporucene']]
    extra = ''.join(f'\\def\\{k}{{{v}}}' for k, v in doporuc[1].items())
    r.append(f'%    napr. \\def\\sekmeritko{{{fmt_m(doporuc[0])}}}{extra}')
    r += [CARA2,
          '%  BARVY  (\\colorlet{jmeno}{barva}  nebo  \\definecolor{jmeno}{HTML}{RRGGBB})',
          '%    v preambuli               -> plati pro vsechny obrazky z teto sbirky',
          '%    uvnitr figure pred \\input -> jen pro tento obrazek']
    for jm, v, popis in barvy_z(t):
        r.append(f'%    {jm:<15}{fmt_barva(v):<24}{popis}')
    model = barvy_modelu(p)
    if model:
        r += [CARA2, f'%  BARVY MODELU  (pevne v PDF; meni se v {j}.py, promenne B_...)']
        for jm, h, popis in model:
            r.append(f'%    {jm:<15}{"#" + h:<24}{ascii(popis)}')
    r.append(CARA)
    p['soubor'].write_text('\n'.join(r) + '\n' + t, encoding='utf-8')


# ---------------------------------------------------------------- ukazky
UKAZKA = r'''%% Ukazka pouziti obrazku "%(nazev_a)s".
%% Prelozte:  pdflatex ukazka.tex   (soubor %(jmeno)s.tex musi lezet vedle)
\documentclass[a4paper,11pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[czech]{babel}
\usepackage[margin=25mm]{geometry}

%% --- jedine, co obrazek potrebuje: ---------------------------------------
\usepackage{tikz}
\usetikzlibrary{arrows.meta,calc}
%% -------------------------------------------------------------------------

%% (volitelne) barvy pro VSECHNY obrazky v dokumentu, napr.:
%% \colorlet{obrTok}{red!75!black}

\begin{document}
\section*{%(nazev)s}
%(popis)s

\begin{figure}[htbp]
  \centering
  %(def_dop)s\input{%(jmeno)s}
  \caption{Doporučené nastavení%(cap_dop)s}
\end{figure}

\begin{figure}[htbp]
  \centering
  %(def_mal)s%% plati jen uvnitr tohoto figure
  \input{%(jmeno)s}
  \caption{Menší měřítko: %(def_mal_s)s. Písmo a tloušťky čar zůstávají.}
\end{figure}

\begin{figure}[htbp]
  \centering
%(barvy)s  %(def_dop)s\input{%(jmeno)s}
  \caption{Vlastní barvy jen pro tento obrázek (\texttt{\string\colorlet} před \texttt{\string\input}).}
\end{figure}

\clearpage
\subsection*{Všechny volby a barvy}
\begin{tabular}{@{}ll@{}}
%(tab_volby)s\end{tabular}

\medskip
\begingroup %% vzorky vychozich barev (stejne definice jako uvnitr obrazku)
%(defin)s\begin{tabular}{@{}lll@{}}
%(tab_barvy)s\end{tabular}
\endgroup
%(tab_model)s\end{document}
'''

ZMENY = {  # ukazkova zmena barev: prvni dve barvy z tohoto seznamu, ktere obrazek ma
    'obrTok': 'blue!70!black', 'obrZelezo': 'orange!15', 'obrUsek3': 'red!25',
    'obrUsek4': 'green!25', 'obrPomocna': 'teal', 'obrCara': 'black!70',
}


def esc(s):
    return s.replace('\\', '\\textbackslash ').replace('{', '\\{').replace('}', '\\}').replace('%', '\\%').replace('_', '\\_')


def tt(s):
    return '\\texttt{' + esc(s) + '}'


def ukazka(p):
    t = telo(p['soubor'])
    bar = barvy_z(t)
    jmena = [b[0] for b in bar]
    zm = [(k, v) for k, v in ZMENY.items() if k in jmena][:2]
    dop = p['meritka'][p['doporucene']]
    mal = p['meritka'][0]
    def_dop = f'\\def\\sekmeritko{{{fmt_m(dop[0])}}}{defs(dop[1])}%\n  ' if (dop[0] != 1 or dop[1]) else ''
    dmal = f'\\def\\sekmeritko{{{fmt_m(mal[0])}}}{defs(mal[1])}'
    tex = UKAZKA % {
        'nazev_a': ascii(p['nazev']), 'nazev': p['nazev'], 'popis': p['popis'], 'jmeno': p['jmeno'],
        'def_dop': def_dop,
        'cap_dop': f' (\\texttt{{\\string\\sekmeritko}} = {fmt_m(dop[0])})',
        'def_mal': dmal, 'def_mal_s': tt(dmal),
        'barvy': ''.join(f'  \\colorlet{{{k}}}{{{v}}}%\n' for k, v in zm),
        'tab_volby': ''.join(f'{tt(chr(92) + "def" + chr(92) + k + "{" + v + "}")} & {cz_v(k, popis).replace('%', chr(92) + '%').replace('ψ', '$\\psi$')} \\\\\n'
                             for k, v, popis in volby_z(t)),
        'tab_barvy': ''.join(f'\\fcolorbox{{black!40}}{{{jm}}}{{\\rule{{0pt}}{{2mm}}\\hspace{{7mm}}}} & {tt(jm)} & {cz_b(jm, popis).replace('ψ', '$\\psi$')} \\\\\n'
                             for jm, v, popis in bar),
        'defin': ''.join(
            (f'\\definecolor{{{jm}}}{{HTML}}{{{v[5:]}}}' if v.startswith('HTML:') else f'\\colorlet{{{jm}}}{{{v}}}') + '%\n'
            for jm, v, _ in bar),
        'tab_model': '' if not barvy_modelu(p) else (
            f'\n\\medskip\n\\noindent Barvy modelu (pevné v PDF, mění se v {tt(p["jmeno"] + ".py")}):\n\n\\smallskip\n'
            '\\begin{tabular}{@{}lll@{}}\n'
            + ''.join(f'\\fcolorbox[HTML]{{888888}}{{{h}}}{{\\rule{{0pt}}{{2mm}}\\hspace{{7mm}}}} & {tt(jm)} & {popis} \\\\\n'
                      for jm, h, popis in barvy_modelu(p)) + '\\end{tabular}\n'),
    }
    (p['slozka'] / 'ukazka.tex').write_text(tex, encoding='utf-8')


SKUP = r'''%% Ukazka: vsechny obrazky kategorie "%(nazev_a)s" v jedne mrizce (jako v diplomove praci).
%% Prelozte z teto slozky:  pdflatex ukazka_%(slozka)s.tex
\documentclass[a4paper,11pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[czech]{babel}
\usepackage[margin=25mm]{geometry}
\usepackage{subcaption}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,calc}
\begin{document}
\begin{figure}[htbp]
  \centering
%(telo)s  \caption{%(nazev)s}
\end{figure}
\end{document}
'''


def skupina(kat):
    s = SKUPINY.get(kat['slozka'])
    if not s:
        return None
    sirka, sloupcu, seznam = s
    r = []
    for i, (j, cap) in enumerate(seznam):
        r.append(f'  \\begin{{subfigure}}[b]{{{sirka}}}\n    \\centering\n'
                 f'    \\makebox[\\linewidth]{{\\input{{{j}/{j}}}}}\n    \\caption{{{cap}}}\n  \\end{{subfigure}}')
        r.append('\\hfill\n' if (i + 1) % sloupcu else '\n\n  \\bigskip\n')
    telo_ = ''.join(r).rstrip().removesuffix('\\bigskip').rstrip() + '\n\n'
    tex = SKUP % {'nazev_a': ascii(kat['nazev']), 'slozka': kat['slozka'], 'telo': telo_, 'nazev': kat['nazev']}
    cil = OBR / kat['slozka'] / f'ukazka_{kat["slozka"]}.tex'
    cil.write_text(tex, encoding='utf-8')
    return cil


def preloz_soubor(path):
    with tempfile.TemporaryDirectory() as d0:
        # kopie slozky do docasneho adresare: cesta k repu muze obsahovat diakritiku (Windows + pdflatex)
        d = Path(d0) / 'src'
        shutil.copytree(path.parent, d, ignore=shutil.ignore_patterns(*(GENEROVANE - {'ukazka.tex'}), 'ukazka_*.pdf', '*.py'))
        kopie = d / path.name
        kopie.write_text(BEZ_CASU + kopie.read_text(encoding='utf-8'), encoding='utf-8')
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', path.name],
                           cwd=d, capture_output=True, text=True, encoding='latin-1')
        if r.returncode != 0:
            log = (d / path.with_suffix('.log').name).read_text(encoding='latin-1')
            raise RuntimeError(f'{path}:\n' + '\n'.join(l for l in log.splitlines() if l.startswith('!'))[:800])
        warn = [l for l in (d / path.with_suffix('.log').name).read_text(encoding='latin-1').splitlines()
                if 'Overfull \\hbox' in l]
        return d, warn, shutil.copy(d / path.with_suffix('.pdf').name, path.with_suffix('.pdf'))


# ---------------------------------------------------------------- nahledy
def nahledy(p):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        shutil.copy(p['soubor'], d / 'obr.tex')   # cesta k repu muze obsahovat diakritiku
        for f in prilohy(p):
            shutil.copy(p['slozka'] / f, d / f)
        src = 'obr'
        m, v = p['meritka'][p['doporucene']]
        pdf = preloz(DOC % (PREAMBULE_MIN, f'{{\\def\\sekmeritko{{{fmt_m(m)}}}{defs(v)}\\input{{{src}}}}}'), d, 'nahled')
        png(pdf, p['slozka'] / 'nahled.png', DPI_NAHLED)
        bunky = ' & '.join(f'{{\\def\\sekmeritko{{{fmt_m(m)}}}{defs(v)}\\input{{{src}}}}}' for m, v in p['meritka'])
        popisy = ' & '.join('\\small\\ttfamily ' + esc(f'\\def\\sekmeritko{{{fmt_m(m)}}}' + defs(v))
                            for m, v in p['meritka'])
        n = len(p['meritka'])
        tab = f'\\begin{{tabular}}{{@{{}}{"c@{\\hspace{10mm}}" * (n - 1)}c@{{}}}}\n{bunky}\\\\[3mm]\n{popisy}\n\\end{{tabular}}'
        pdf = preloz(DOC % (PREAMBULE_MIN, tab), d, 'meritka')
        png(pdf, p['slozka'] / 'meritka.png', DPI_MERITKA)


# ---------------------------------------------------------------- barvy
def hex_barev(vsechny):
    """vsechny: list (jmeno, vychozi) v poradi definice -> {jmeno: 'RRGGBB'}"""
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        defin = ''.join(
            (f'\\definecolor{{{j}}}{{HTML}}{{{v[5:]}}}' if v.startswith('HTML:') else f'\\colorlet{{{j}}}{{{v}}}') + '\n'
            for j, v in vsechny)
        vypis = ''.join(f'\\extractcolorspecs{{{j}}}{{\\m}}{{\\s}}\\convertcolorspec{{\\m}}{{\\s}}{{HTML}}\\h'
                        f'\\typeout{{BARVA {j} \\h}}\n' for j, _ in vsechny)
        tex = f'\\documentclass{{article}}\\usepackage{{xcolor}}\n{defin}\\begin{{document}}\n{vypis}x\\end{{document}}\n'
        preloz(tex, d, 'barvy')
        log = (d / 'barvy.log').read_text(encoding='latin-1')
        return dict(re.findall(r'^BARVA (\w+) (\w{6})', log, re.M))


def paleta():
    """Sjednoti barvy ze vsech obrazku: jmeno -> dict(vychozi, popis, obrazky)."""
    pal = {}
    for p in polozky():
        for j, v, popis in barvy_z(telo(p['soubor'])):
            e = pal.setdefault(j, {'vychozi': v, 'popis': popis, 'obrazky': []})
            if e['vychozi'] != v:
                print(f'POZOR: barva {j} ma ruzne vychozi hodnoty ({e["vychozi"]} / {v})', file=sys.stderr)
            e['obrazky'].append(p)
    return pal


def barvy_tex(pal):
    r = ['% ============================================================================',
         '%  Globalni paleta pro vsechny obrazky ze sbirky',
         '%  Pouziti: zkopirujte do preambule (za \\usepackage{tikz}) radky, ktere chcete',
         '%  zmenit, nebo cely soubor nactete:  \\input{barvy}',
         '%  Obrazky barvy jen "nabizeji" -- co nadefinujete vy, ma vzdy prednost.',
         '%  Poradi je dulezite: obrSilocara se odvozuje z obrTok.',
         '% ============================================================================', '']
    skup = [('Spolecne barvy', lambda j: not j.startswith(('obrUsek', 'obrFaze', 'obrStator', 'obrRotor',
                                                             'obrHridel', 'obrMezera', 'obrObrys', 'obrPsi'))),
            ('Lozisko (useky reluktancni site, faze)', lambda j: True)]
    hotovo = set()
    for nazev, f in skup:
        r.append(f'% --- {nazev}')
        for j, e in pal.items():
            if j in hotovo or not f(j):
                continue
            hotovo.add(j)
            v = e['vychozi']
            cmd = f'\\definecolor{{{j}}}{{HTML}}{{{v[5:]}}}' if v.startswith('HTML:') else f'\\colorlet{{{j}}}{{{v}}}'
            pouziti = ', '.join(p['jmeno'] for p in e['obrazky'])
            r.append(f'{cmd:<44}% {e["popis"]}')
            r.append(f'{"":<44}%   pouziva: {pouziti}')
        r.append('')
    (KOREN / 'barvy.tex').write_text('\n'.join(r), encoding='utf-8')


def vzorky(pal, hx):
    d = KOREN / 'dokumentace' / 'barvy'
    d.mkdir(parents=True, exist_ok=True)
    for j in pal:
        h = hx[j]
        (d / f'{j}.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="28" height="14">'
            f'<rect x="0.5" y="0.5" width="27" height="13" rx="2" fill="#{h}" stroke="#888"/></svg>\n')
    for p in polozky():
        for j, h, _ in barvy_modelu(p):
            (d / f'{p["jmeno"]}-{j}.svg').write_text(
                f'<svg xmlns="http://www.w3.org/2000/svg" width="28" height="14">'
                f'<rect x="0.5" y="0.5" width="27" height="13" rx="2" fill="#{h}" stroke="#888"/></svg>\n')


# ---------------------------------------------------------------- README
def tab_barvy(bar, hx, prefix):
    r = ['| | Barva | Výchozí | Význam |', '|---|---|---|---|']
    for j, v, popis in bar:
        r.append(f'| ![]({prefix}dokumentace/barvy/{j}.svg) | `{j}` | `{fmt_md(v)}` | {cz_b(j, popis)} |')
    return '\n'.join(r)


def tab_modelu(p, prefix):
    model = barvy_modelu(p)
    if not model:
        return ''
    r = ['', '### Barvy modelu', '',
         f'Jsou pevně v PDF, z LaTeXu je změnit nejde. Mění se ve skriptu [`{p["jmeno"]}.py`]({p["jmeno"]}.py), '
         'který se pak musí spustit znovu (po pushi to udělá GitHub). Na obrázku je odstín ještě upravený světlem.', '',
         '| | Proměnná | Barva | Význam |', '|---|---|---|---|']
    r += [f'| ![]({prefix}dokumentace/barvy/{p["jmeno"]}-{j}.svg) | `{j}` | `#{h}` | {popis} |' for j, h, popis in model]
    return '\n'.join(r) + '\n'


def readme_obrazek(p, hx):
    t = telo(p['soubor'])
    j = p['jmeno']
    m, v = p['meritka'][p['doporucene']]
    vol = '\n'.join(f'| `\\def\\{k}{{{val}}}` | {cz_v(k, popis)} |' for k, val, popis in volby_z(t))
    dop = f'\\def\\sekmeritko{{{fmt_m(m)}}}' + defs(v)
    pril = prilohy(p)
    kopie = (f'Zkopírujte [`{j}.tex`]({j}.tex) ' + ''.join(f'a [`{f}`]({f}) ' for f in pril)
             + ('(oba soubory vždy spolu) ' if pril else '') + 'vedle svého dokumentu (nebo do složky `obrazky/`).')
    txt = f'''# {p["nazev"]}

{md(p["popis"])}

![{p["nazev"]}](nahled.png)

## Použití

1. {kopie}
2. Do preambule přidejte (pokud tam ještě není):

   ```latex
   \\usepackage{{tikz}}
   \\usetikzlibrary{{arrows.meta,calc}}
   ```

3. Vložte obrázek:

   ```latex
   \\begin{{figure}}[htbp]
     \\centering
     {dop}% volitelné
     \\input{{{j}}}          % případně \\input{{obrazky/{j}}}
     \\caption{{{p["nazev"]}}}
   \\end{{figure}}
   ```

Kompletní přeložitelný příklad: [`ukazka.tex`](ukazka.tex) → [`ukazka.pdf`](ukazka.pdf).

## Měřítko

`\\sekmeritko` mění jen geometrii, písmo a tloušťky čar zůstávají stejné.
Náhled ve skutečném poměru velikostí:

![Měřítka](meritka.png)

## Volby

Zapisují se před `\\input`. Uvnitř prostředí `figure` platí jen pro daný obrázek.

| Volba | Význam |
|---|---|
{vol}

## Barvy

Změna barvy: `\\colorlet{{jméno}}{{barva}}` (nebo `\\definecolor{{jméno}}{{HTML}}{{RRGGBB}}`).
V preambuli platí pro všechny obrázky sbírky, uvnitř `figure` před `\\input` jen pro jeden obrázek.

{tab_barvy(barvy_z(t), hx, "../../../")}
{tab_modelu(p, "../../../")}'''
    (p['slozka'] / 'README.md').write_text(txt, encoding='utf-8')


def readme_kategorie(kat, sk):
    r = [f'# {kat["nazev"]}', '', md(kat['popis']), '']
    if sk:
        r += [f'Všechny obrázky v jedné mřížce: [`{sk.name}`]({sk.name}) → [`{sk.with_suffix(".pdf").name}`]({sk.with_suffix(".pdf").name})', '']
    r += galerie([p for p in polozky() if p['kat'] is kat], '')
    (OBR / kat['slozka'] / 'README.md').write_text('\n'.join(r) + '\n', encoding='utf-8')


def galerie(ps, prefix, sloupcu=3):
    r = ['<table>']
    for i in range(0, len(ps), sloupcu):
        r.append('<tr>')
        for p in ps[i:i + sloupcu]:
            rel = f'{prefix}{p["jmeno"]}'
            r.append(f'<td align="center" valign="bottom" width="{100 // sloupcu}%">'
                     f'<a href="{rel}"><img src="{rel}/nahled.png" width="240"></a><br>'
                     f'<a href="{rel}"><b>{p["nazev"]}</b></a><br><code>{p["jmeno"]}.tex</code></td>')
        r.append('</tr>')
    r.append('</table>')
    return r


def readme_koren(pal, hx):
    gal = []
    for kat in KATEGORIE:
        ps = [p for p in polozky() if p['kat'] is kat]
        gal += [f'### [{kat["nazev"]}](obrazky/{kat["slozka"]})', '', md(kat['popis']), '']
        gal += galerie(ps, f'obrazky/{kat["slozka"]}/') + ['']
    pal_r = ['| | Barva | Výchozí | Význam | Obrázky |', '|---|---|---|---|---|']
    for j, e in pal.items():
        n = len(e['obrazky'])
        kde = 'všechny' if n == len(list(polozky())) else (', '.join(p['jmeno'] for p in e['obrazky']) if n <= 4 else f'{n} obrázků')
        pal_r.append(f'| ![](dokumentace/barvy/{j}.svg) | `{j}` | `{fmt_md(e["vychozi"])}` | {cz_b(j, e["popis"])} | {kde} |')
    strom = []
    for kat in KATEGORIE:
        strom.append(f'│   ├── {kat["slozka"]}/')
        for jm, _, _ in kat['obrazky'][:1]:
            strom += [f'│   │   ├── {jm}/',
                      f'│   │   │   ├── {jm}.tex      ← tento soubor zkopírujte',
                      f'│   │   │   ├── ukazka.tex / .pdf',
                      f'│   │   │   ├── nahled.png, meritka.png',
                      f'│   │   │   └── README.md']
        if len(kat['obrazky']) > 1:
            strom.append('│   │   └── …')
    txt = (KOREN / 'nastroje' / 'README.sablona.md').read_text(encoding='utf-8')
    txt = txt.replace('{{GALERIE}}', '\n'.join(gal)).replace('{{PALETA}}', '\n'.join(pal_r)) \
             .replace('{{STROM}}', '\n'.join(strom)).replace('{{POCET}}', str(len(list(polozky()))))
    (KOREN / 'README.md').write_text(txt, encoding='utf-8')


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--kontrola', action='store_true', help='jen prelozit ukazky (bez zapisu nahledu)')
    ap.add_argument('--bez-nahledu', action='store_true')
    a = ap.parse_args()
    for prg in ('pdflatex', 'pdftoppm'):
        if not shutil.which(prg) and not (a.kontrola and prg == 'pdftoppm'):
            sys.exit(f'Chybi program "{prg}" v PATH (pdflatex: TeX Live/MiKTeX, pdftoppm: poppler).')
    _doplnit_katalog()
    ps = list(polozky())
    for p in ps:
        if p['soubor'].exists() and not barvy_z(telo(p['soubor'])):
            print(f'POZNAMKA: {p["kat"]["slozka"]}/{p["jmeno"]} nema zadne \\obrBarva{{...}} -> barvy nejdou menit.')
    for p in ps:
        assert p['soubor'].exists(), p['soubor']
    if not a.kontrola:
        for p in ps:
            hlavicka(p)
            ukazka(p)
    sk = {kat['slozka']: (skupina(kat) if not a.kontrola else
                          (OBR / kat['slozka'] / f'ukazka_{kat["slozka"]}.tex'
                           if kat['slozka'] in SKUPINY else None)) for kat in KATEGORIE}
    chyby = 0
    for p in ps:
        try:
            _, warn, _ = preloz_soubor(p['slozka'] / 'ukazka.tex')
            print(f'ok  {p["kat"]["slozka"]}/{p["jmeno"]}' + (f'  ({len(warn)}x overfull)' if warn else ''))
            if not a.kontrola and not a.bez_nahledu:
                nahledy(p)
        except RuntimeError as e:
            chyby += 1
            print('CHYBA', e, file=sys.stderr)
    for f in filter(None, sk.values()):
        try:
            preloz_soubor(f)
            print(f'ok  {f.relative_to(KOREN)}')
        except RuntimeError as e:
            chyby += 1
            print('CHYBA', e, file=sys.stderr)
    if not a.kontrola:
        pal = paleta()
        hx = hex_barev([(j, e['vychozi']) for j, e in pal.items()])
        barvy_tex(pal)
        vzorky(pal, hx)
        for p in ps:
            readme_obrazek(p, hx)
        for kat in KATEGORIE:
            readme_kategorie(kat, sk[kat['slozka']])
        readme_koren(pal, hx)
    sys.exit(1 if chyby else 0)


if __name__ == '__main__':
    main()
