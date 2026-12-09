# Geometrie výseče – stator

Detail statoru: body $P_0$ až $P_3$, $S_d$, $R_s$, $x_c$, most $h_j$, oblouky kolem $S_j$.

![Geometrie výseče – stator](nahled.png)

## Použití

1. Zkopírujte [`vysec_stator.tex`](vysec_stator.tex) vedle svého dokumentu (nebo do složky `obrazky/`).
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
     \input{vysec_stator}          % případně \input{obrazky/vysec_stator}
     \caption{Geometrie výseče – stator}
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

## Barvy

Změna barvy: `\colorlet{jméno}{barva}` (nebo `\definecolor{jméno}{HTML}{RRGGBB}`).
V preambuli platí pro všechny obrázky sbírky, uvnitř `figure` před `\input` jen pro jeden obrázek.

| | Barva | Výchozí | Význam |
|---|---|---|---|
| ![](../../../dokumentace/barvy/obrCara.svg) | `obrCara` | `black` | hlavní čáry a text |
| ![](../../../dokumentace/barvy/obrZelezo.svg) | `obrZelezo` | `black!8` | výplň železa / magnetického obvodu |
| ![](../../../dokumentace/barvy/obrPozadi.svg) | `obrPozadi` | `white` | pozadí: drážky, výřezy, výplň součástek |
| ![](../../../dokumentace/barvy/obrPomocna.svg) | `obrPomocna` | `black!50` | pomocné a odkazové čáry |
