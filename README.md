# TikZ obrázky – magnetické obvody a AML

Sbírka 22 parametrických TikZ obrázků z diplomové práce *Identifikace parametrů aktivního magnetického ložiska* (VUT FEKT).
Každý obrázek je **jediný `.tex` soubor**, který stačí zkopírovat a vložit přes `\input`. Nic dalšího se instalovat nemusí.
(Výjimkou je 3D ložisko: to má vedle `.tex` ještě vektorové `.pdf` a kopírují se oba.)

Součástí je i [skript pro MATLAB](#parametry-reluktanční-sítě-matlab), který z rozměrů ložiska spočítá parametry reluktanční sítě.

## Rychlý start

1. Najděte obrázek v [galerii](#galerie) a stáhněte jeho `.tex` (např. [`usek_konstantni.tex`](obrazky/typ_useky/usek_konstantni/usek_konstantni.tex)).
2. Do preambule dokumentu přidejte dva řádky:

   ```latex
   \usepackage{tikz}
   \usetikzlibrary{arrows.meta,calc}
   ```

3. Vložte obrázek:

   ```latex
   \begin{figure}[htbp]
     \centering
     \input{usek_konstantni}      % soubor leží vedle vašeho .tex
     \caption{Úsek s konstantním průřezem}
   \end{figure}
   ```

Hotovo. Funguje s pdfLaTeXem, XeLaTeXem i LuaLaTeXem a s českým `babel` (aktivní pomlčka obrázkům nevadí).
Pokud knihovny v preambuli chybí, překlad skončí srozumitelnou hláškou, co doplnit.

## Měřítko a písmo

Před `\input` lze nastavit volby. Uvnitř prostředí `figure` platí jen pro daný obrázek:

```latex
\begin{figure}[htbp]
  \centering
  \def\sekmeritko{0.8}     % zmenší geometrii na 80 %
  \input{uzel_tri}
  \caption{Reluktanční uzel}
\end{figure}
```

`\sekmeritko` mění **jen geometrii**, písmo a tloušťky čar zůstávají, takže popisky mají v celé práci stejnou velikost.
Každý obrázek má ve své složce náhled `meritka.png` se třemi měřítky ve skutečném poměru velikostí.
Některé obrázky mají další volby (např. `\vysfont` – velikost písma, `\sekPolohy` – polohy silokřivek); vypisuje je hlavička souboru i README obrázku.

## Barvy

Všechny barvy mají jména začínající `obr…` a jsou **sdílené** napříč sbírkou. Obrázek barvu jen „nabízí“ –
když ji nadefinujete vy, má přednost.

```latex
% v preambuli → změní všechny obrázky v dokumentu
\colorlet{obrTok}{blue!70!black}
\definecolor{obrZelezo}{HTML}{EEEEEE}

% uvnitř figure před \input → změní jen tento obrázek
\begin{figure}[htbp]
  \centering
  \colorlet{obrTok}{orange!80!black}
  \input{prechod_vysec}
  \caption{…}
\end{figure}
```

Celou paletu s výchozími hodnotami najdete v [`barvy.tex`](barvy.tex) – zkopírujte z ní řádky, které chcete změnit.

| | Barva | Výchozí | Význam | Obrázky |
|---|---|---|---|---|
| ![](dokumentace/barvy/obrCara.svg) | `obrCara` | `black` | hlavní čáry a text | všechny |
| ![](dokumentace/barvy/obrZelezo.svg) | `obrZelezo` | `black!8` | výplň železa / magnetického obvodu | 17 obrázků |
| ![](dokumentace/barvy/obrPort.svg) | `obrPort` | `blue!18!white!80!blue` | porty (plochy vstupu/výstupu toku) | 7 obrázků |
| ![](dokumentace/barvy/obrPopisPortu.svg) | `obrPopisPortu` | `blue!60!black` | popisky portů | 7 obrázků |
| ![](dokumentace/barvy/obrTok.svg) | `obrTok` | `red!75!black` | magnetický tok: šipky a popisky | 10 obrázků |
| ![](dokumentace/barvy/obrSilocara.svg) | `obrSilocara` | `obrTok!60` | silokřivky (výchozí: odvozeno z obrTok) | 7 obrázků |
| ![](dokumentace/barvy/obrPomocna.svg) | `obrPomocna` | `black!50` | pomocné a odkazové čáry | 16 obrázků |
| ![](dokumentace/barvy/obrPozadi.svg) | `obrPozadi` | `white` | pozadí: drážky, výřezy, výplň součástek | 9 obrázků |
| ![](dokumentace/barvy/obrObrys.svg) | `obrObrys` | `black!60` | obrysy úseků | aml_sit, lozisko_vysec |
| ![](dokumentace/barvy/obrUsek3.svg) | `obrUsek3` | `HTML E8A0B8` | úsek 3 (uzel Y) / fáze A | aml_sit, lozisko_vysec |
| ![](dokumentace/barvy/obrUsek4.svg) | `obrUsek4` | `HTML 83CAB3` | úsek 4 (most) / fáze B | aml_sit, lozisko_vysec |
| ![](dokumentace/barvy/obrUsek5.svg) | `obrUsek5` | `HTML B9B4ED` | úsek 5 (uzel R) / fáze C | aml_sit, lozisko_vysec |
| ![](dokumentace/barvy/obrFazeA.svg) | `obrFazeA` | `HTML D4537E` | popisky fáze A | aml_sit |
| ![](dokumentace/barvy/obrFazeB.svg) | `obrFazeB` | `HTML 1D9E75` | popisky fáze B | aml_sit |
| ![](dokumentace/barvy/obrFazeC.svg) | `obrFazeC` | `HTML 7F77DD` | popisky fáze C | aml_sit |
| ![](dokumentace/barvy/obrPsi.svg) | `obrPsi` | `blue!80!black` | spřažený tok ψ | aml_sit |
| ![](dokumentace/barvy/obrStator.svg) | `obrStator` | `HTML EBEAE7` | stator (mimo úseky) | lozisko_vysec |
| ![](dokumentace/barvy/obrRotor.svg) | `obrRotor` | `HTML C9D0DC` | rotor (mimo úseky) | lozisko_vysec |
| ![](dokumentace/barvy/obrHridel.svg) | `obrHridel` | `HTML F8F7F6` | hřídel | lozisko_vysec |
| ![](dokumentace/barvy/obrUsek1a.svg) | `obrUsek1a` | `HTML F8CD8E` | úsek 1a | lozisko_vysec |
| ![](dokumentace/barvy/obrUsek1b.svg) | `obrUsek1b` | `HTML E1B67D` | úsek 1b | lozisko_vysec |
| ![](dokumentace/barvy/obrUsek2.svg) | `obrUsek2` | `HTML 91BFED` | úsek 2 (zub) | lozisko_vysec |
| ![](dokumentace/barvy/obrUsek6.svg) | `obrUsek6` | `HTML EAA48D` | úsek 6 | lozisko_vysec |
| ![](dokumentace/barvy/obrMezera.svg) | `obrMezera` | `HTML D3D1CB` | vzduchová mezera | lozisko_vysec |
| ![](dokumentace/barvy/obrPolN.svg) | `obrPolN` | `red!28` | severní pól (tok jde do rotoru) | hetero_homo |
| ![](dokumentace/barvy/obrPolS.svg) | `obrPolS` | `blue!25` | jižní pól (tok jde z rotoru) | hetero_homo |

## Galerie

### [Typizované úseky reluktanční sítě](obrazky/typ_useky)

Základní geometrie úseků magnetického obvodu ve 2D řezu: směr toku, porty a silokřivky.

<table>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/typ_useky/usek_konstantni"><img src="obrazky/typ_useky/usek_konstantni/nahled.png" width="240"></a><br><a href="obrazky/typ_useky/usek_konstantni"><b>Úsek s konstantním průřezem</b></a><br><code>usek_konstantni.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/typ_useky/usek_linearni"><img src="obrazky/typ_useky/usek_linearni/nahled.png" width="240"></a><br><a href="obrazky/typ_useky/usek_linearni"><b>Úsek s lineárně proměnným průřezem</b></a><br><code>usek_linearni.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/typ_useky/vysec_radialni"><img src="obrazky/typ_useky/vysec_radialni/nahled.png" width="240"></a><br><a href="obrazky/typ_useky/vysec_radialni"><b>Kruhová výseč – radiální tok</b></a><br><code>vysec_radialni.tex</code></td>
</tr>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/typ_useky/vysec_obvodova"><img src="obrazky/typ_useky/vysec_obvodova/nahled.png" width="240"></a><br><a href="obrazky/typ_useky/vysec_obvodova"><b>Kruhová výseč – obvodový tok</b></a><br><code>vysec_obvodova.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/typ_useky/prechod_obdelnik"><img src="obrazky/typ_useky/prechod_obdelnik/nahled.png" width="240"></a><br><a href="obrazky/typ_useky/prechod_obdelnik"><b>Přechod toku v obdélníku</b></a><br><code>prechod_obdelnik.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/typ_useky/prechod_vysec"><img src="obrazky/typ_useky/prechod_vysec/nahled.png" width="240"></a><br><a href="obrazky/typ_useky/prechod_vysec"><b>Přechod toku v kruhové výseči</b></a><br><code>prechod_vysec.tex</code></td>
</tr>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/typ_useky/uzel_tri"><img src="obrazky/typ_useky/uzel_tri/nahled.png" width="240"></a><br><a href="obrazky/typ_useky/uzel_tri"><b>Reluktanční uzel tří cest</b></a><br><code>uzel_tri.tex</code></td>
</tr>
</table>

### [Typy drážek (RMxprt)](obrazky/RMxprt)

Šest typů drážek statoru podle Ansys RMxprt. Všechny mají stejný rámeček, takže je lze skládat vedle sebe do mřížky.

<table>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/RMxprt/drazka_typ1"><img src="obrazky/RMxprt/drazka_typ1/nahled.png" width="240"></a><br><a href="obrazky/RMxprt/drazka_typ1"><b>Drážka typu 1</b></a><br><code>drazka_typ1.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/RMxprt/drazka_typ2"><img src="obrazky/RMxprt/drazka_typ2/nahled.png" width="240"></a><br><a href="obrazky/RMxprt/drazka_typ2"><b>Drážka typu 2</b></a><br><code>drazka_typ2.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/RMxprt/drazka_typ3"><img src="obrazky/RMxprt/drazka_typ3/nahled.png" width="240"></a><br><a href="obrazky/RMxprt/drazka_typ3"><b>Drážka typu 3</b></a><br><code>drazka_typ3.tex</code></td>
</tr>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/RMxprt/drazka_typ4"><img src="obrazky/RMxprt/drazka_typ4/nahled.png" width="240"></a><br><a href="obrazky/RMxprt/drazka_typ4"><b>Drážka typu 4</b></a><br><code>drazka_typ4.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/RMxprt/drazka_typ5"><img src="obrazky/RMxprt/drazka_typ5/nahled.png" width="240"></a><br><a href="obrazky/RMxprt/drazka_typ5"><b>Drážka typu 5</b></a><br><code>drazka_typ5.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/RMxprt/drazka_typ6"><img src="obrazky/RMxprt/drazka_typ6/nahled.png" width="240"></a><br><a href="obrazky/RMxprt/drazka_typ6"><b>Drážka typu 6</b></a><br><code>drazka_typ6.tex</code></td>
</tr>
</table>

### [Aktivní magnetické ložisko](obrazky/lozisko)

Geometrie a reluktanční síť dvanáctipólového radiálního AML.

<table>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/lozisko/aml_sit"><img src="obrazky/lozisko/aml_sit/nahled.png" width="240"></a><br><a href="obrazky/lozisko/aml_sit"><b>Reluktanční síť AML</b></a><br><code>aml_sit.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/lozisko/lozisko_vysec"><img src="obrazky/lozisko/lozisko_vysec/nahled.png" width="240"></a><br><a href="obrazky/lozisko/lozisko_vysec"><b>Výseč ložiska s úseky sítě</b></a><br><code>lozisko_vysec.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/lozisko/vysec_rotor"><img src="obrazky/lozisko/vysec_rotor/nahled.png" width="240"></a><br><a href="obrazky/lozisko/vysec_rotor"><b>Geometrie výseče – rotor</b></a><br><code>vysec_rotor.tex</code></td>
</tr>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/lozisko/vysec_stator"><img src="obrazky/lozisko/vysec_stator/nahled.png" width="240"></a><br><a href="obrazky/lozisko/vysec_stator"><b>Geometrie výseče – stator</b></a><br><code>vysec_stator.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/lozisko/lozisko3d"><img src="obrazky/lozisko/lozisko3d/nahled.png" width="240"></a><br><a href="obrazky/lozisko/lozisko3d"><b>Radiální AML ve 3D</b></a><br><code>lozisko3d.tex</code></td>
<td align="center" valign="bottom" width="33%"><a href="obrazky/lozisko/lozisko3d_predmag"><img src="obrazky/lozisko/lozisko3d_predmag/nahled.png" width="240"></a><br><a href="obrazky/lozisko/lozisko3d_predmag"><b>Radiální AML ve 3D s předmagnetizačním vinutím</b></a><br><code>lozisko3d_predmag.tex</code></td>
</tr>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/lozisko/hetero_homo"><img src="obrazky/lozisko/hetero_homo/nahled.png" width="240"></a><br><a href="obrazky/lozisko/hetero_homo"><b>Heteropolární a homopolární uspořádání</b></a><br><code>hetero_homo.tex</code></td>
</tr>
</table>

### [Příklady magnetických obvodů](obrazky/priklady)

Jednoduché magnetické obvody s cívkami pro výklad.

<table>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/priklady/jadro8"><img src="obrazky/priklady/jadro8/nahled.png" width="240"></a><br><a href="obrazky/priklady/jadro8"><b>Jádro tvaru osmičky</b></a><br><code>jadro8.tex</code></td>
</tr>
</table>

### [Bloková schémata](obrazky/schemata)

Bloková a signálová schémata k identifikaci a řízení.

<table>
<tr>
<td align="center" valign="bottom" width="33%"><a href="obrazky/schemata/prbs"><img src="obrazky/schemata/prbs/nahled.png" width="240"></a><br><a href="obrazky/schemata/prbs"><b>Generátor PRBS</b></a><br><code>prbs.tex</code></td>
</tr>
</table>


## Parametry reluktanční sítě (MATLAB)

Složka [`getParametersScript`](getParametersScript) obsahuje funkci, která z tabulky rozměrů spočítá efektivní délky
a průřezy úseků sítě (čísla úseků viz [výseč ložiska](obrazky/lozisko/lozisko_vysec)):

```matlab
addpath('getParametersScript')
p = getParameters();      % např. p.P2 = [l_ef, A_ef] zubu v m a m²
```

Vstupy, výstupy a kontrolní hodnoty popisuje [README skriptu](getParametersScript/README.md).

## Struktura repozitáře

```
├── README.md
├── barvy.tex                 ← globální paleta (volitelné)
├── obrazky/
│   ├── typ_useky/
│   │   ├── usek_konstantni/
│   │   │   ├── usek_konstantni.tex      ← tento soubor zkopírujte
│   │   │   ├── ukazka.tex / .pdf
│   │   │   ├── nahled.png, meritka.png
│   │   │   └── README.md
│   │   └── …
│   ├── RMxprt/
│   │   ├── drazka_typ1/
│   │   │   ├── drazka_typ1.tex      ← tento soubor zkopírujte
│   │   │   ├── ukazka.tex / .pdf
│   │   │   ├── nahled.png, meritka.png
│   │   │   └── README.md
│   │   └── …
│   ├── lozisko/
│   │   ├── aml_sit/
│   │   │   ├── aml_sit.tex      ← tento soubor zkopírujte
│   │   │   ├── ukazka.tex / .pdf
│   │   │   ├── nahled.png, meritka.png
│   │   │   └── README.md
│   │   └── …
│   ├── priklady/
│   │   ├── jadro8/
│   │   │   ├── jadro8.tex      ← tento soubor zkopírujte
│   │   │   ├── ukazka.tex / .pdf
│   │   │   ├── nahled.png, meritka.png
│   │   │   └── README.md
│   ├── schemata/
│   │   ├── prbs/
│   │   │   ├── prbs.tex      ← tento soubor zkopírujte
│   │   │   ├── ukazka.tex / .pdf
│   │   │   ├── nahled.png, meritka.png
│   │   │   └── README.md
│   └── <kategorie>/ukazka_<kategorie>.tex   ← mřížka všech obrázků kategorie
├── getParametersScript/      ← MATLAB: parametry reluktanční sítě z rozměrů
├── dokumentace/barvy/        ← vzorky barev pro README
├── .github/workflows/obrazky.yml   ← po pushi vše překreslí GitHub
└── nastroje/
    ├── katalog.py            ← názvy, popisy, měřítka náhledů
    ├── sestav.py             ← generuje hlavičky, ukázky, náhledy a README
    └── requirements-3d.txt   ← balíčky pro 3D modely
```

## Úpravy a nové obrázky

Náhledy, ukázky, hlavičky souborů i všechna README se generují skriptem. Po každém pushi do `main` ho spustí GitHub
(`.github/workflows/obrazky.yml`) a výsledek sám commitne; pak stačí `git pull`. Lokálně (potřebuje `pdflatex` a `pdftoppm`):

```bash
python3 nastroje/sestav.py              # vše
python3 nastroje/sestav.py --kontrola   # jen ověří, že se vše přeloží
```

Nový obrázek: vložte `obrazky/<kategorie>/<jmeno>/<jmeno>.tex` (tělo začíná `\begingroup` a barvami přes
`\obrBarva{obrJmeno}{výchozí}`, viz existující soubory) a pushněte ho. Obrázek i novou kategorii najde sám;
hezčí název, popis a měřítka náhledu doplníte řádkem v `nastroje/katalog.py`.
Hlavičku souboru (komentáře nahoře) i `README.md` v kořeni a v `obrazky/` skript přepisuje – needitujte je ručně (kořenové README se mění v `nastroje/README.sablona.md`).

3D model: změňte jeho skript (např. `obrazky/lozisko/lozisko3d/lozisko3d.py`) a pushněte. GitHub ho přepočítá, jen když
se skript opravdu změnil. Lokálně: `pip install -r nastroje/requirements-3d.txt`, spustit skript a pak `sestav.py`.
