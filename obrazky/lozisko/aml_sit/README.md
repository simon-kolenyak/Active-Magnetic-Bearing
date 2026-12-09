# Reluktanční síť AML

Topologie reluktanční sítě dvanáctipólového ložiska s podbarvením fází. Velikost písma se nastavuje zvlášť (`\vysfont`); poměr `\vysfont`/`\sekmeritko` držte zhruba do 16, jinak se popisky nevejdou do zubů.

![Reluktanční síť AML](nahled.png)

## Použití

1. Zkopírujte [`aml_sit.tex`](aml_sit.tex) vedle svého dokumentu (nebo do složky `obrazky/`).
2. Do preambule přidejte (pokud tam ještě není):

   ```latex
   \usepackage{tikz}
   \usetikzlibrary{arrows.meta,calc}
   ```

3. Vložte obrázek:

   ```latex
   \begin{figure}[htbp]
     \centering
     \def\sekmeritko{0.5}\def\vysfont{8}% volitelné
     \input{aml_sit}          % případně \input{obrazky/aml_sit}
     \caption{Reluktanční síť AML}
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
| `\def\sekmeritko{0.62}` | měřítko geometrie (písmo a tloušťky čar se nemění) |
| `\def\vysfont{10}` | velikost písma popisků [pt] |
| `\def\podbarveni{100}` | sytost podbarvení úseků [%] |

## Barvy

Změna barvy: `\colorlet{jméno}{barva}` (nebo `\definecolor{jméno}{HTML}{RRGGBB}`).
V preambuli platí pro všechny obrázky sbírky, uvnitř `figure` před `\input` jen pro jeden obrázek.

| | Barva | Výchozí | Význam |
|---|---|---|---|
| ![](../../../dokumentace/barvy/obrCara.svg) | `obrCara` | `black` | hlavní čáry a text |
| ![](../../../dokumentace/barvy/obrPozadi.svg) | `obrPozadi` | `white` | pozadí: drážky, výřezy, výplň součástek |
| ![](../../../dokumentace/barvy/obrObrys.svg) | `obrObrys` | `black!60` | obrysy úseků |
| ![](../../../dokumentace/barvy/obrUsek3.svg) | `obrUsek3` | `HTML E8A0B8` | úsek 3 (uzel Y) / fáze A |
| ![](../../../dokumentace/barvy/obrUsek4.svg) | `obrUsek4` | `HTML 83CAB3` | úsek 4 (most) / fáze B |
| ![](../../../dokumentace/barvy/obrUsek5.svg) | `obrUsek5` | `HTML B9B4ED` | úsek 5 (uzel R) / fáze C |
| ![](../../../dokumentace/barvy/obrFazeA.svg) | `obrFazeA` | `HTML D4537E` | popisky fáze A |
| ![](../../../dokumentace/barvy/obrFazeB.svg) | `obrFazeB` | `HTML 1D9E75` | popisky fáze B |
| ![](../../../dokumentace/barvy/obrFazeC.svg) | `obrFazeC` | `HTML 7F77DD` | popisky fáze C |
| ![](../../../dokumentace/barvy/obrTok.svg) | `obrTok` | `red!75!black` | magnetický tok: šipky a popisky |
| ![](../../../dokumentace/barvy/obrPsi.svg) | `obrPsi` | `blue!80!black` | spřažený tok ψ |
