# Radiální AML ve 3D s předmagnetizačním vinutím

Stejné ložisko jako `lozisko3d`, navíc s šesti předmagnetizačními cívkami na statorovém jhu a s výřezy po obvodu statoru, ve kterých cívky leží. Rozměry, kamera i barvy modelu se mění v generátoru `lozisko3d_predmag.py`. Kopírujte vždy `.tex` i `.pdf`, `.tex` ručně neupravujte.

![Radiální AML ve 3D s předmagnetizačním vinutím](nahled.png)

## Použití

1. Zkopírujte [`lozisko3d_predmag.tex`](lozisko3d_predmag.tex) a [`lozisko3d_predmag.pdf`](lozisko3d_predmag.pdf) (oba soubory vždy spolu) vedle svého dokumentu (nebo do složky `obrazky/`).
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
     \input{lozisko3d_predmag}          % případně \input{obrazky/lozisko3d_predmag}
     \caption{Radiální AML ve 3D s předmagnetizačním vinutím}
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
| `\def\lozTxtVinuti{řídicí vinutí}` | text popisku vinutí |
| `\def\lozTxtPredmag{předmag. vinutí}` | text popisku předmagnetizačního vinutí |
| `\def\lozTxtRotor{rotor}` | text popisku rotoru |
| `\def\lozTxtHridel{hřídel}` | text popisku hřídele |

## Barvy

Změna barvy: `\colorlet{jméno}{barva}` (nebo `\definecolor{jméno}{HTML}{RRGGBB}`).
V preambuli platí pro všechny obrázky sbírky, uvnitř `figure` před `\input` jen pro jeden obrázek.

| | Barva | Výchozí | Význam |
|---|---|---|---|
| ![](../../../dokumentace/barvy/obrCara.svg) | `obrCara` | `black` | hlavní čáry a text |

### Barvy modelu

Jsou pevně v PDF, z LaTeXu je změnit nejde. Mění se ve skriptu [`lozisko3d_predmag.py`](lozisko3d_predmag.py), který se pak musí spustit znovu (po pushi to udělá GitHub). Na obrázku je odstín ještě upravený světlem.

| | Proměnná | Barva | Význam |
|---|---|---|---|
| ![](../../../dokumentace/barvy/lozisko3d_predmag-B_STATOR.svg) | `B_STATOR` | `#C3CFDA` | stator |
| ![](../../../dokumentace/barvy/lozisko3d_predmag-B_CIVKA.svg) | `B_CIVKA` | `#E39A5F` | řídicí vinutí |
| ![](../../../dokumentace/barvy/lozisko3d_predmag-B_PREDMAG.svg) | `B_PREDMAG` | `#7DBB8E` | předmagnetizační vinutí |
| ![](../../../dokumentace/barvy/lozisko3d_predmag-B_ROTOR.svg) | `B_ROTOR` | `#8DBBE0` | rotor |
| ![](../../../dokumentace/barvy/lozisko3d_predmag-B_HRIDEL.svg) | `B_HRIDEL` | `#F7F8F9` | hřídel |
