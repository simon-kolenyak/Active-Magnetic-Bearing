# Geometrie výseče – rotor

Osy $y$, $y'$, úhel $\beta$, středy $O$ a $S_j$, poloměry a úhly $\varphi_s$, $\varphi_t$.

![Geometrie výseče – rotor](nahled.png)

## Použití

1. Zkopírujte [`vysec_rotor.tex`](vysec_rotor.tex) vedle svého dokumentu (nebo do složky `obrazky/`).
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
     \input{vysec_rotor}          % případně \input{obrazky/vysec_rotor}
     \caption{Geometrie výseče – rotor}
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
