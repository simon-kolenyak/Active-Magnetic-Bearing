"""Katalog obrazku: nazvy, popisy a meritka pro nahledy.

Barvy a volby se NEPISI sem -- sestav.py je cte primo z .tex souboru
(radky \\obrBarva{...}{...} a \\providecommand{...}{...}).

Meritko: seznam polozek (sekmeritko, {dalsi volby}); 'doporucene' je index
meritka pouziteho pro hlavni nahled a pro ukazku.
"""

KATEGORIE = [
    {
        'slozka': 'typ_useky',
        'nazev': 'Typizované úseky reluktanční sítě',
        'popis': 'Základní geometrie úseků magnetického obvodu ve 2D řezu: '
                 'směr toku, porty a silokřivky.',
        'obrazky': [
            ('usek_konstantni', 'Úsek s konstantním průřezem',
             'Obdélníkový úsek, tok vstupuje portem $A$ a vystupuje protější stranou.'),
            ('usek_linearni', 'Úsek s lineárně proměnným průřezem',
             'Lichoběžníkový úsek s porty $A_1$ a $A_2$ různé šířky.'),
            ('vysec_radialni', 'Kruhová výseč – radiální tok',
             'Silokřivky jsou paprsky ze středu, porty jsou oblouky $r_1$ a $r_2$.'),
            ('vysec_obvodova', 'Kruhová výseč – obvodový tok',
             'Silokřivky jsou soustředné oblouky, porty jsou radiální okraje.'),
            ('prechod_obdelnik', 'Přechod toku v obdélníku',
             'Tok vstupuje spodní stranou $A_1$ a vystupuje kolmou stranou $A_2$.'),
            ('prechod_vysec', 'Přechod toku v kruhové výseči',
             'Přechod z radiálního směru na obvodový (konformní obraz obdélníku).'),
            ('uzel_tri', 'Reluktanční uzel tří cest',
             'Překryv vodorovného úseku a dvou obvodových výsečí se společnou spodní větví.'),
        ],
        'meritka': [(0.6, {}), (0.8, {}), (1.0, {})],
        'doporucene': 2,
        'vyjimky': {'uzel_tri': {'doporucene': 1}},
    },
    {
        'slozka': 'RMxprt',
        'nazev': 'Typy drážek (RMxprt)',
        'popis': 'Šest typů drážek statoru podle Ansys RMxprt. Všechny mají stejný rámeček, '
                 'takže je lze skládat vedle sebe do mřížky.',
        'obrazky': [
            ('drazka_typ1', 'Drážka typu 1', 'Zaoblená ramena klínu, půloblouk na dně.'),
            ('drazka_typ2', 'Drážka typu 2', 'Přímý klín, půloblouk na dně.'),
            ('drazka_typ3', 'Drážka typu 3', 'Přímý klín, ploché dno se zaoblením $R_s$.'),
            ('drazka_typ4', 'Drážka typu 4', 'Zaoblená ramena klínu, ploché dno se zaoblením $R_s$.'),
            ('drazka_typ5', 'Drážka typu 5', 'Nesymetrická: otevření u pravé bočnice, vlevo zkosení, vpravo zářez pro klín.'),
            ('drazka_typ6', 'Drážka typu 6', 'Otevřená drážka se zářezem pro klín a rovnoběžnými bočnicemi.'),
        ],
        'meritka': [(0.6, {}), (0.8, {}), (1.0, {})],
        'doporucene': 2,
    },
    {
        'slozka': 'lozisko',
        'nazev': 'Aktivní magnetické ložisko',
        'popis': 'Geometrie a reluktanční síť dvanáctipólového radiálního AML.',
        'obrazky': [
            ('aml_sit', 'Reluktanční síť AML',
             'Topologie reluktanční sítě dvanáctipólového ložiska s podbarvením fází. '
             'Velikost písma se nastavuje zvlášť (\\verb|\\vysfont|); poměr '
             '\\verb|\\vysfont|/\\verb|\\sekmeritko| držte zhruba do 16, jinak se popisky nevejdou do zubů.'),
            ('lozisko_vysec', 'Výseč ložiska s úseky sítě',
             'Výseč se čtyřmi horními zuby rozdělená na úseky 1a až 6 a vzduchovou mezeru $\\delta$.'),
            ('vysec_rotor', 'Geometrie výseče – rotor',
             'Osy $y$, $y\'$, úhel $\\beta$, středy $O$ a $S_j$, poloměry a úhly $\\varphi_s$, $\\varphi_t$.'),
            ('vysec_stator', 'Geometrie výseče – stator',
             'Detail statoru: body $P_0$ až $P_3$, $S_d$, $R_s$, $x_c$, most $h_j$, oblouky kolem $S_j$.'),
            ('lozisko3d', 'Radiální AML ve 3D',
             'Celé ložisko v pohledu zepředu-shora: stator s 12 drážkami, cívky, rotor a hřídel, s popisky. '
             'Ložisko je vektorové PDF z generátoru \\verb|lozisko3d.py| (rozměry, kamera, světlo i barvy modelu se '
             'mění tam); \\verb|lozisko3d.tex| ho vloží a přidá popisky v TikZu písmem dokumentu. '
             'Kopírujte vždy oba soubory, \\verb|.tex| ručně neupravujte.'),
            ('lozisko3d_predmag', 'Radiální AML ve 3D s předmagnetizačním vinutím',
             'Stejné ložisko jako \\verb|lozisko3d|, navíc s šesti předmagnetizačními cívkami na statorovém jhu '
             'a s výřezy po obvodu statoru, ve kterých cívky leží. Rozměry, kamera i barvy modelu se mění v generátoru '
             '\\verb|lozisko3d_predmag.py|. Kopírujte vždy \\verb|.tex| i \\verb|.pdf|, \\verb|.tex| ručně neupravujte.'),
            ('hetero_homo', 'Heteropolární a homopolární uspořádání',
             'Vlevo se póly N a S střídají po obvodu a tok se uzavírá v rovině řezu. Vpravo jsou v rovině řezu '
             'jen póly N, tok pokračuje osou rotoru do druhé roviny s póly S (podélný řez). '
             'Podélný řez skryje \\verb|\\hhPodelny{0}|.'),
        ],
        'meritka': [(0.6, {}), (0.8, {}), (1.0, {})],
        'doporucene': 1,
        'vyjimky': {
            'aml_sit': {'meritka': [(0.4, {'vysfont': '6.5'}), (0.5, {'vysfont': '8'}), (0.62, {'vysfont': '10'})],
                        'doporucene': 1},
            'vysec_rotor': {'meritka': [(0.8, {}), (1.0, {}), (1.2, {})], 'doporucene': 1},
            'vysec_stator': {'meritka': [(0.8, {}), (1.0, {}), (1.2, {})], 'doporucene': 1},
            'lozisko3d': {'meritka': [(0.7, {}), (0.85, {}), (1.0, {})], 'doporucene': 2},
            'lozisko3d_predmag': {'meritka': [(0.7, {}), (0.85, {}), (1.0, {})], 'doporucene': 2},
            'hetero_homo': {'meritka': [(0.8, {}), (0.9, {}), (1.0, {})], 'doporucene': 2},
        },
    },
    {
        'slozka': 'priklady',
        'nazev': 'Příklady magnetických obvodů',
        'popis': 'Jednoduché magnetické obvody s cívkami pro výklad.',
        'obrazky': [
            ('jadro8', 'Jádro tvaru osmičky',
             'Dvě cívky $N_1$, $N_2$ a smyčkové toky $\\Phi_1$, $\\Phi_2$, které se potkávají v prostředním sloupku.'),
        ],
        'meritka': [(0.4, {}), (0.55, {}), (0.8, {})],
        'doporucene': 1,
    },
    {
        'slozka': 'schemata',
        'nazev': 'Bloková schémata',
        'popis': 'Bloková a signálová schémata k identifikaci a řízení.',
        'obrazky': [
            ('prbs', 'Generátor PRBS',
             'Lineární zpětnovazební posuvný registr: $n$ zpožďovacích členů $z^{-1}$, odbočky $x_1$ až $x_n$ '
             's koeficienty $a_1$ až $a_n$, součet modulo 2 a výstup $u(k)$. Bloky mají pevnou velikost, '
             'proto nejděte pod \\verb|\\sekmeritko{0.8}|.'),
        ],
        'meritka': [(0.8, {}), (0.9, {}), (1.0, {})],
        'doporucene': 2,
    },
]

# Skupinove ukazky (mrizky jako v praci): slozka -> (sirka podobrazku, sloupcu, seznam (jmeno, titulek))
SKUPINY = {
    'typ_useky': ('0.48\\linewidth', 2, [
        ('usek_konstantni', 'Konstantní průřez'), ('usek_linearni', 'Lineárně proměnný průřez'),
        ('vysec_radialni', 'Kruhová výseč, radiální tok'), ('vysec_obvodova', 'Kruhová výseč, obvodový tok'),
        ('prechod_obdelnik', 'Přechod, obdélník'), ('prechod_vysec', 'Přechod, kruhová výseč')]),
    'RMxprt': ('0.30\\linewidth', 3, [(f'drazka_typ{i}', f'Typ {i}') for i in range(1, 7)]),
    'lozisko': ('0.49\\linewidth', 2, [('vysec_rotor', 'Rotor'), ('vysec_stator', 'Stator')]),
}

# Popisy barev s diakritikou pro README a ukazky (v .tex jsou bez diakritiky)
POPISY_BAREV = {
    'obrCara': 'hlavní čáry a text',
    'obrZelezo': 'výplň železa / magnetického obvodu',
    'obrPozadi': 'pozadí: drážky, výřezy, výplň součástek',
    'obrPomocna': 'pomocné a odkazové čáry',
    'obrTok': 'magnetický tok: šipky a popisky',
    'obrSilocara': 'silokřivky (výchozí: odvozeno z obrTok)',
    'obrPort': 'porty (plochy vstupu/výstupu toku)',
    'obrPopisPortu': 'popisky portů',
    'obrObrys': 'obrysy úseků',
    'obrStator': 'stator (mimo úseky)',
    'obrRotor': 'rotor (mimo úseky)',
    'obrHridel': 'hřídel',
    'obrUsek1a': 'úsek 1a',
    'obrUsek1b': 'úsek 1b',
    'obrUsek2': 'úsek 2 (zub)',
    'obrUsek3': 'úsek 3 (uzel Y) / fáze A',
    'obrUsek4': 'úsek 4 (most) / fáze B',
    'obrUsek5': 'úsek 5 (uzel R) / fáze C',
    'obrUsek6': 'úsek 6',
    'obrMezera': 'vzduchová mezera',
    'obrFazeA': 'popisky fáze A',
    'obrFazeB': 'popisky fáze B',
    'obrFazeC': 'popisky fáze C',
    'obrPsi': 'spřažený tok ψ',
    'obrPolN': 'severní pól (tok jde do rotoru)',
    'obrPolS': 'jižní pól (tok jde z rotoru)',
}
POPISY_VOLEB = {
    'sekmeritko': 'měřítko geometrie (písmo a tloušťky čar se nemění)',
    'sekPolohy': 'relativní polohy silokřivek na portech (čísla 0…1)',
    'vysfont': 'velikost písma popisků [pt]',
    'podbarveni': 'sytost podbarvení úseků [%]',
    'lozPopisky': 'popisky: 1 = zobrazit, 0 = skrýt',
    'hhPodelny': 'podélný řez u homopolárního: 1 = zobrazit, 0 = skrýt',
    'hhTxtHetero': 'text pod levou částí',
    'hhTxtHomo': 'text pod pravou částí',
    'lozTxtStator': 'text popisku statoru',
    'lozTxtVinuti': 'text popisku vinutí',
    'lozTxtPredmag': 'text popisku předmagnetizačního vinutí',
    'lozTxtRotor': 'text popisku rotoru',
    'lozTxtHridel': 'text popisku hřídele',
}

# Barvy 3D modelu: promenna ve skriptu .py -> vyznam (hodnoty cte sestav.py primo ze skriptu)
POPISY_MODELU = {
    'B_STATOR': 'stator',
    'B_CIVKA': 'řídicí vinutí',
    'B_PREDMAG': 'předmagnetizační vinutí',
    'B_ROTOR': 'rotor',
    'B_HRIDEL': 'hřídel',
}
