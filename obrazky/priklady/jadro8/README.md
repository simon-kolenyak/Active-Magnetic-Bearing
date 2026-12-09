# Jádro tvaru osmičky

Dvě cívky $N_1$, $N_2$ a smyčkové toky $\Phi_1$, $\Phi_2$, které se potkávají v prostředním sloupku.

![Jádro tvaru osmičky](nahled.png)

## Použití

1. Zkopírujte [`jadro8.tex`](jadro8.tex) vedle svého dokumentu (nebo do složky `obrazky/`).
2. Do preambule přidejte (pokud tam ještě není):

   ```latex
   \usepackage{tikz}
   \usetikzlibrary{arrows.meta,calc}
   ```

3. Vložte obrázek:

   ```latex
   \begin{figure}[htbp]
     \centering
     \def\sekmeritko{0.55}% volitelné
     \input{jadro8}          % případně \input{obrazky/jadro8}
     \caption{Jádro tvaru osmičky}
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
| `\def\vysfont{10}` | velikost písma popisků [pt] |

## Barvy

Změna barvy: `\colorlet{jméno}{barva}` (nebo `\definecolor{jméno}{HTML}{RRGGBB}`).
V preambuli platí pro všechny obrázky sbírky, uvnitř `figure` před `\input` jen pro jeden obrázek.

| | Barva | Výchozí | Význam |
|---|---|---|---|
| ![](../../../dokumentace/barvy/obrCara.svg) | `obrCara` | `black` | hlavní čáry a text |
| ![](../../../dokumentace/barvy/obrZelezo.svg) | `obrZelezo` | `black!8` | výplň železa / magnetického obvodu |
| ![](../../../dokumentace/barvy/obrTok.svg) | `obrTok` | `red!75!black` | magnetický tok: šipky a popisky |
| ![](../../../dokumentace/barvy/obrPomocna.svg) | `obrPomocna` | `black!50` | pomocné a odkazové čáry |
