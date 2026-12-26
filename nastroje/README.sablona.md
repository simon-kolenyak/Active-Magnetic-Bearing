# TikZ obrázky – magnetické obvody a AML

Sbírka {{POCET}} parametrických TikZ obrázků z diplomové práce *Identifikace parametrů aktivního magnetického ložiska* (VUT FEKT).
Každý obrázek je **jediný `.tex` soubor**, který stačí zkopírovat a vložit přes `\input`. Nic dalšího se instalovat nemusí.
(Výjimkou je 3D ložisko: to má vedle `.tex` ještě vektorové `.pdf` a kopírují se oba.)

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

## Struktura repozitáře

```
├── README.md
├── barvy.tex                 ← globální paleta (volitelné)
├── obrazky/
{{STROM}}
│   └── <kategorie>/ukazka_<kategorie>.tex   ← mřížka všech obrázků kategorie
├── dokumentace/barvy/        ← vzorky barev pro README
└── nastroje/
    ├── katalog.py            ← názvy, popisy, měřítka náhledů
    ├── sestav.py             ← generuje hlavičky, ukázky, náhledy a README
    └── kontrola-github.yml   ← GitHub Actions: přesuňte do .github/workflows/
```

## Úpravy a nové obrázky

Náhledy, ukázky, hlavičky souborů i všechna README se generují skriptem (potřebuje `pdflatex` a `pdftoppm`):

```bash
python3 nastroje/sestav.py              # vše
python3 nastroje/sestav.py --kontrola   # jen ověří, že se vše přeloží
```

Nový obrázek: vložte `obrazky/<kategorie>/<jmeno>/<jmeno>.tex` (tělo začíná `\begingroup` a barvami přes
`\obrBarva{obrJmeno}{výchozí}`, viz existující soubory) a spusťte skript. Obrázek i novou kategorii najde sám;
hezčí název, popis a měřítka náhledu doplníte řádkem v `nastroje/katalog.py`.
Hlavičku souboru (komentáře nahoře) i všechna `README.md` skript přepisuje – needitujte je ručně.

Automatická kontrola na GitHubu: přesuňte `nastroje/kontrola-github.yml` do `.github/workflows/kontrola.yml`;
při každém pushi se pak ověří, že se všechny ukázky přeloží.
