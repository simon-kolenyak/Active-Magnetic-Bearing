# Výseč ložiska s úseky sítě

Výseč se čtyřmi horními zuby rozdělená na úseky 1a až 6 a vzduchovou mezeru $\delta$.

![Výseč ložiska s úseky sítě](nahled.png)

## Použití

1. Zkopírujte [`lozisko_vysec.tex`](lozisko_vysec.tex) vedle svého dokumentu (nebo do složky `obrazky/`).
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
     \input{lozisko_vysec}          % případně \input{obrazky/lozisko_vysec}
     \caption{Výseč ložiska s úseky sítě}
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
| `\def\sekmeritko{0.88}` | měřítko geometrie (písmo a tloušťky čar se nemění) |
| `\def\vysfont{10}` | velikost písma popisků [pt] |

## Barvy

Změna barvy: `\colorlet{jméno}{barva}` (nebo `\definecolor{jméno}{HTML}{RRGGBB}`).
V preambuli platí pro všechny obrázky sbírky, uvnitř `figure` před `\input` jen pro jeden obrázek.

| | Barva | Výchozí | Význam |
|---|---|---|---|
| ![](../../../dokumentace/barvy/obrCara.svg) | `obrCara` | `black` | hlavní čáry a text |
| ![](../../../dokumentace/barvy/obrObrys.svg) | `obrObrys` | `black!60` | obrysy úseků |
| ![](../../../dokumentace/barvy/obrStator.svg) | `obrStator` | `HTML EBEAE7` | stator (mimo úseky) |
| ![](../../../dokumentace/barvy/obrRotor.svg) | `obrRotor` | `HTML C9D0DC` | rotor (mimo úseky) |
| ![](../../../dokumentace/barvy/obrHridel.svg) | `obrHridel` | `HTML F8F7F6` | hřídel |
| ![](../../../dokumentace/barvy/obrUsek1a.svg) | `obrUsek1a` | `HTML F8CD8E` | úsek 1a |
| ![](../../../dokumentace/barvy/obrUsek1b.svg) | `obrUsek1b` | `HTML E1B67D` | úsek 1b |
| ![](../../../dokumentace/barvy/obrUsek2.svg) | `obrUsek2` | `HTML 91BFED` | úsek 2 (zub) |
| ![](../../../dokumentace/barvy/obrUsek3.svg) | `obrUsek3` | `HTML E8A0B8` | úsek 3 (uzel Y) / fáze A |
| ![](../../../dokumentace/barvy/obrUsek4.svg) | `obrUsek4` | `HTML 83CAB3` | úsek 4 (most) / fáze B |
| ![](../../../dokumentace/barvy/obrUsek5.svg) | `obrUsek5` | `HTML B9B4ED` | úsek 5 (uzel R) / fáze C |
| ![](../../../dokumentace/barvy/obrUsek6.svg) | `obrUsek6` | `HTML EAA48D` | úsek 6 |
| ![](../../../dokumentace/barvy/obrMezera.svg) | `obrMezera` | `HTML D3D1CB` | vzduchová mezera |
