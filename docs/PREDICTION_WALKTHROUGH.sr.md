# Jedno predviđanje, korak po korak: od sirovih ulaza do prijavljenog rezultata

[English](PREDICTION_WALKTHROUGH.md)

Svaki broj ispod daje naučeni čitljivi model zadatka **occupancy** (da li je kancelarija zauzeta?), u konfiguraciji potvrđenoj u E12: ekspertske grupe, min-max atributi, najviše tri literala po iskazu, izvorne vrednosti i njihove promene, početak iz korelacija na učenju bez pretrage, logistička regresija iznad formula (C = 10, izabrano u razvoju, E23). Model je naučen na 8.143 razvojnih redova i primenjen na jedan red test skupa (ponedeljak 2015-02-16 12:04; test skup ima ukupno 12.417 redova). Ovu stranu piše skripta [`scripts/prediction_walkthrough.py`](../scripts/prediction_walkthrough.py).

## 1. Sirovi ulazi

Promenljive koje koriste konačni iskazi, za ovaj red (sat je zapisan kao sinus i kosinus, pa je cos = −1 podne):

| promenljiva | x |
|---|---|
| Temperature | 21,500 |
| Light | 454,000 |
| CO2 | 949,333 |
| hour_cos | −1,000 |
| weekday | 1,000 |

## 2. Primarni atributi: *"x je visoko"*

Svaka promenljiva postaje stepen istinitosti, min-max skaliranjem naučenim na razvojnim redovima: a(x) = 0,01 + 0,98 · (x − min) / (max − min), odsečeno na [0,01, 0,99].

| promenljiva | min na učenju | max na učenju | a(x) |
|---|---|---|---|
| Temperature | 19,000 | 23,180 | 0,596 |
| Light | 0,000 | 1.546,333 | 0,298 |
| CO2 | 412,750 | 2.028,500 | 0,335 |
| hour_cos | −1,000 | 1,000 | 0,010 |
| weekday | 0,000 | 1,000 | 0,990 |

## 3. Jedan iskaz po grupi: njegov generalizovani Bulov polinom

Iskaz je konjunkcija literala; pod proizvodom njegova vrednost je proizvod vrednosti literala, sa 1 − a za negirani literal (¬). To je stepen u kome ceo iskaz važi.

| grupa | iskaz | GBP pod proizvodom | vrednost φ⊗ |
|---|---|---|---|
| thermal | Temperature high | 0,596 | 0,596 |
| light | Light high | 0,298 | 0,298 |
| air | CO2 high | 0,335 | 0,335 |
| calendar | weekday high AND hour_cos NOT high | 0,990 · (1 − 0,010) | 0,980 |

## 4. Model iznad formula: logička agregacija

Logistička regresija vidi svaki iskaz standardizovan na razvojnim redovima, z = (φ⊗ − prosek) / sd, i dodaje ponderisane vrednosti slobodnom članu: logit = w₀ + Σ wₖ zₖ. Doprinos iskaza je wₖ zₖ.

| grupa | φ⊗ | prosek na učenju | sd na učenju | z | težina w | doprinos w·z |
|---|---|---|---|---|---|---|
| thermal | 0,596 | 0,390 | 0,238 | 0,87 | −1,03 | −0,89 |
| light | 0,298 | 0,086 | 0,123 | 1,72 | 3,36 | 5,77 |
| air | 0,335 | 0,128 | 0,191 | 1,09 | 1,41 | 1,54 |
| calendar | 0,980 | 0,300 | 0,348 | 1,95 | 0,74 | 1,45 |
| slobodni član w₀ |  |  |  |  |  | −4,23 |
| **logit** |  |  |  |  |  | **3,64** |

## 5. Predviđanje

p = 1 / (1 + e^(−logit)) = 1 / (1 + e^(−3,641)) = **0,974**. Prostorija je bila zauzeta.

## 6. Od predviđanja do prijavljenog rezultata

Isti koraci daju verovatnoću pᵢ za svaki red test skupa, a log-gubitak iz README-a je njihova prosečna kazna, −(1/n) Σ [yᵢ log pᵢ + (1 − yᵢ) log(1 − pᵢ)] = **0,0596** na 12.417 redova (ROC-AUC 0,9954). Drugi red, ponedeljak 2015-02-16 03:00: iskazi daju thermal 0,336, light 0,010, air 0,284, calendar 0,152, logit −5,21, p = 0,005 (prostorija je bila prazna).

## Kako se čita

Ovde najviše doprinosi iskaz o osvetljenosti. Vrednost iskaza je stepen istinitosti, a ne verovatnoća, i model je poredi sa uobičajenim nivoom iskaza (z): vrednost iznad proseka na učenju gura predviđanje u smeru znaka težine, a vrednost ispod proseka u suprotnom smeru.
