# Parametry reluktanční sítě (MATLAB)

Funkce `getParameters` spočítá z rozměrů ložiska efektivní délky a průřezy všech úseků reluktanční sítě.
Vrátí je spolu s parametry vinutí a B–H křivkou v jedné struktuře, kterou lze rovnou použít v modelu.

| Soubor | Obsah |
|---|---|
| [`getParameters.m`](getParameters.m) | výpočet |
| [`PhysicalDimensions.xlsx`](PhysicalDimensions.xlsx) | rozměry ložiska a počty závitů (formát exportu proměnných z Ansysu) |
| [`B_H_M400-50A.xlsx`](B_H_M400-50A.xlsx) | B–H křivka použitá pro materiál M400-50A |

## Použití

Potřebuje MATLAB R2020b nebo novější, žádný toolbox. Všechny tři soubory musí ležet v jedné složce na cestě MATLABu:

```matlab
addpath('getParametersScript')
p = getParameters();

mu0 = 4e-7*pi;
R_delta = p.g0 / (mu0*p.CSAps)         % reluktance vzduchové mezery (rotor ve středu)
R_2     = p.P2(1) / (mu0*4000*p.P2(2)) % reluktance zubu pro mu_r = 4000
```

Rozměry se mění v `PhysicalDimensions.xlsx`. Každý řádek sloupce A je text `Název,Variable,"hodnota s jednotkou"`,
např. `Hs2,Variable,"28mm"`. Délky zadávejte v mm. Přímo ve skriptu jsou jen počet drážek `Q`, délka svazku `lFe`,
činitel plnění `kFe` a odpor vinutí `Rcoil`.

## Výstup

Úseky `P…` jsou dvojice `[l_ef, A_ef]` v metrech a metrech čtverečních. Číslování odpovídá obrázku
[Výseč ložiska s úseky sítě](../obrazky/lozisko/lozisko_vysec) (ten je jen schematický, poměry rozměrů má jiné).
Hodnoty v tabulce platí pro přiložené rozměry a hodí se ke kontrole.

| Pole | Úsek | l_ef [mm] | A_ef [mm²] |
|---|---|---:|---:|
| `P1a` | špička zubu | 1,996 | 851,2 |
| `P1b` | klín | 2,211 | 763,8 |
| `P2` | zub | 28,988 | 667,2 |
| `P3t` | uzel statoru, rameno k zubu | 5,804 | 667,2 |
| `P3y` | uzel statoru, rameno do jha | 21,282 | 669,0 |
| `P4` | most nad drážkou | 5,505 | 669,0 |
| `P5r` | uzel rotoru, rameno k zubu | 11,311 | 821,0 |
| `P5t` | uzel rotoru, rameno do jha rotoru | 4,389 | 1591,3 |
| `P6` | rotor pod otevřením drážky | 2,072 | 1306,8 |

| Pole | Význam |
|---|---|
| `g0` | nominální vzduchová mezera [m] |
| `CSAps` | efektivní průřez vzduchové mezery [m²] |
| `NumOfSegments` | počet segmentů (`Q/2`) |
| `Nbias`, `Nctrl` | počet závitů předmagnetizační a řídicí cívky |
| `Ibias` | předmagnetizační proud [A] |
| `Rcoil` | odpor vinutí [Ω] |
| `MaterialBH.B`, `MaterialBH.H` | B–H křivka [T], [A/m] |
