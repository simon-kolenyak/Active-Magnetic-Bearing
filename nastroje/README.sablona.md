# TikZ obrázky – magnetické obvody a AML

Sbírka {{POCET}} parametrických TikZ obrázků z diplomové práce *Identifikace parametrů aktivního magnetického ložiska* (VUT FEKT).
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

{{PALETA}}

## Galerie

{{GALERIE}}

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
{{STROM}}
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
