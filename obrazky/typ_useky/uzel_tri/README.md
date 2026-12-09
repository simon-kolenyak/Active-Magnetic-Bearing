# Reluktanční uzel tří cest

Překryv vodorovného úseku a dvou obvodových výsečí se společnou spodní větví.

![Reluktanční uzel tří cest](nahled.png)

## Použití

1. Zkopírujte [`uzel_tri.tex`](uzel_tri.tex) vedle svého dokumentu (nebo do složky `obrazky/`).
2. Do preambule přidejte (pokud tam ještě není):

   ```latex
   \usepackage{tikz}
   \usetikzlibrary{arrows.meta,calc}
   ```

3. Vložte obrázek:

   ```latex
   \begin{figure}[htbp]
     \centering
     \def\sekmeritko{0.8}% volitelné
     \input{uzel_tri}          % případně \input{obrazky/uzel_tri}
     \caption{Reluktanční uzel tří cest}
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
| `\def\sekPolohy{0.2,0.4,0.6,0.8}` | relativní polohy silokřivek na portech (čísla 0…1) |

## Barvy

Změna barvy: `\colorlet{jméno}{barva}` (nebo `\definecolor{jméno}{HTML}{RRGGBB}`).
V preambuli platí pro všechny obrázky sbírky, uvnitř `figure` před `\input` jen pro jeden obrázek.

| | Barva | Výchozí | Význam |
|---|---|---|---|
| ![](../../../dokumentace/barvy/obrCara.svg) | `obrCara` | `black` | hlavní čáry a text |
| ![](../../../dokumentace/barvy/obrZelezo.svg) | `obrZelezo` | `black!8` | výplň železa / magnetického obvodu |
| ![](../../../dokumentace/barvy/obrPort.svg) | `obrPort` | `blue!18!white!80!blue` | porty (plochy vstupu/výstupu toku) |
| ![](../../../dokumentace/barvy/obrPopisPortu.svg) | `obrPopisPortu` | `blue!60!black` | popisky portů |
| ![](../../../dokumentace/barvy/obrTok.svg) | `obrTok` | `red!75!black` | magnetický tok: šipky a popisky |
| ![](../../../dokumentace/barvy/obrSilocara.svg) | `obrSilocara` | `obrTok!60` | silokřivky (výchozí: odvozeno z obrTok) |
