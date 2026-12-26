# Radiální AML ve 3D

Celé ložisko v pohledu zepředu-shora: stator s 12 drážkami, cívky, rotor a hřídel, s popisky. Ložisko je vektorové PDF z generátoru `lozisko3d.py` (rozměry, kamera, světlo i barvy modelu se mění tam); `lozisko3d.tex` ho vloží a přidá popisky v TikZu písmem dokumentu. Kopírujte vždy oba soubory, `.tex` ručně neupravujte.

![Radiální AML ve 3D](nahled.png)

## Použití

1. Zkopírujte [`lozisko3d.tex`](lozisko3d.tex) a [`lozisko3d.pdf`](lozisko3d.pdf) (oba soubory vždy spolu) vedle svého dokumentu (nebo do složky `obrazky/`).
2. Do preambule přidejte (pokud tam ještě není):

   ```latex
   \usepackage{tikz}
   \usetikzlibrary{arrows.meta,calc}
   ```

3. Vložte obrázek:

   ```latex
   \begin{figure}[htbp]
     \centering
     \def\sekmeritko{1}% volitelné
     \input{lozisko3d}          % případně \input{obrazky/lozisko3d}
     \caption{Radiální AML ve 3D}
   \end{figure}
   ```

Kompletní přeložitelný příklad: [`ukazka.tex`](ukazka.tex) → [`ukazka.pdf`](ukazka.pdf).

## Měřítko

`\sekmeritko` mění jen geometrii, písmo a tloušťky čar zůstávají stejné.
Náhled ve skutečném poměru velikostí:

![Měřítka](meritka.png)

## Volby

Zapisují se před `\input`. Uvnitř prostředí `figure` platí jen pro daný obrázek.

| Volba | Význam |
|---|---|
| `\def\sekmeritko{1}` | měřítko geometrie (písmo a tloušťky čar se nemění) |
| `\def\lozPopisky{1}` | popisky: 1 = zobrazit, 0 = skrýt |
| `\def\lozTxtStator{stator}` | text popisku statoru |
| `\def\lozTxtVinuti{vinutí}` | text popisku vinutí |
| `\def\lozTxtMezera{vzduchová mezera}` | text popisku vzduchové mezery |
| `\def\lozTxtRotor{rotor}` | text popisku rotoru |
| `\def\lozTxtHridel{hřídel}` | text popisku hřídele |

## Barvy

Změna barvy: `\colorlet{jméno}{barva}` (nebo `\definecolor{jméno}{HTML}{RRGGBB}`).
V preambuli platí pro všechny obrázky sbírky, uvnitř `figure` před `\input` jen pro jeden obrázek.

| | Barva | Výchozí | Význam |
|---|---|---|---|
| ![](../../../dokumentace/barvy/obrCara.svg) | `obrCara` | `black` | hlavní čáry a text |
