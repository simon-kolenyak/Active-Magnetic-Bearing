# Heteropolární a homopolární uspořádání

Vlevo se póly N a S střídají po obvodu a tok se uzavírá v rovině řezu. Vpravo jsou v rovině řezu jen póly N, tok pokračuje osou rotoru do druhé roviny s póly S (podélný řez). Podélný řez skryje `\hhPodelny{0}`.

![Heteropolární a homopolární uspořádání](nahled.png)

## Použití

1. Zkopírujte [`hetero_homo.tex`](hetero_homo.tex) vedle svého dokumentu (nebo do složky `obrazky/`).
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
     \input{hetero_homo}          % případně \input{obrazky/hetero_homo}
     \caption{Heteropolární a homopolární uspořádání}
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
| `\def\hhPodelny{1}` | podélný řez u homopolárního: 1 = zobrazit, 0 = skrýt |
| `\def\hhTxtHetero{heteropolární}` | text pod levou částí |
| `\def\hhTxtHomo{homopolární}` | text pod pravou částí |

## Barvy

Změna barvy: `\colorlet{jméno}{barva}` (nebo `\definecolor{jméno}{HTML}{RRGGBB}`).
V preambuli platí pro všechny obrázky sbírky, uvnitř `figure` před `\input` jen pro jeden obrázek.

| | Barva | Výchozí | Význam |
|---|---|---|---|
| ![](../../../dokumentace/barvy/obrCara.svg) | `obrCara` | `black` | hlavní čáry a text |
| ![](../../../dokumentace/barvy/obrZelezo.svg) | `obrZelezo` | `black!8` | výplň železa / magnetického obvodu |
| ![](../../../dokumentace/barvy/obrPolN.svg) | `obrPolN` | `red!28` | severní pól (tok jde do rotoru) |
| ![](../../../dokumentace/barvy/obrPolS.svg) | `obrPolS` | `blue!25` | jižní pól (tok jde z rotoru) |
| ![](../../../dokumentace/barvy/obrTok.svg) | `obrTok` | `red!75!black` | magnetický tok: šipky a popisky |
| ![](../../../dokumentace/barvy/obrPomocna.svg) | `obrPomocna` | `black!50` | pomocné a odkazové čáry |
