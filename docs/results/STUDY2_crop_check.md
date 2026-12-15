# Study 2: is there a second crop-recommendation dataset?

Written by `scripts/crop_pair_check.py`. Rows are matched across files on the four variables all of them share (temperature, humidity, pH, rainfall), rounded to 4 decimals. Files: Study 1's file (randalakab mirror): `https://huggingface.co/datasets/randalakab/Crop-recommendation/resolve/main/crop_recommendation.csv`; Kaggle file (Samarth-27 mirror): `https://huggingface.co/datasets/Samarth-27/Crop-Recommendation-Parameters/resolve/main/Crop_recommendation.csv`; candidate cpdata.csv (MuraliKrish): `https://huggingface.co/datasets/MuraliKrish/cropData/resolve/main/cpdata.csv`.

## The files

| file | rows | crops | variables | N, P, K integers |
|---|---|---|---|---|
| Study 1's file (randalakab mirror) | 2200 | 22 | N, P, K, temperature, humidity, ph, rainfall | no |
| Kaggle file (Samarth-27 mirror) | 2200 | 22 | N, P, K, temperature, humidity, ph, rainfall | yes |
| candidate cpdata.csv (MuraliKrish) | 3100 | 31 | temperature, humidity, ph, rainfall | absent |

## Rows of the file in the row found in the file in the column

| | Study 1's file (randalakab mirror) | Kaggle file (Samarth-27 mirror) | candidate cpdata.csv (MuraliKrish) |
|---|---|---|---|
| Study 1's file (randalakab mirror) | 2200 | 0 | 0 |
| Kaggle file (Samarth-27 mirror) | 0 | 2200 | 2200 |
| candidate cpdata.csv (MuraliKrish) | 0 | 2200 | 3100 |

Shared crop labels (names normalised): Study 1's file (randalakab mirror) ∩ Kaggle file (Samarth-27 mirror): 22; Study 1's file (randalakab mirror) ∩ candidate cpdata.csv (MuraliKrish): 22; Kaggle file (Samarth-27 mirror) ∩ candidate cpdata.csv (MuraliKrish): 22.

## Distributions (mean ± sd)

| variable | Study 1's file (randalakab mirror) | Kaggle file (Samarth-27 mirror) | candidate cpdata.csv (MuraliKrish) | KS Kaggle vs Study 1 |
|---|---|---|---|---|
| N | 48.25 ± 39.37 | 50.55 ± 36.92 | – | 0.133 (p 2.7e-17) |
| P | 48.45 ± 31.71 | 53.36 ± 32.99 | – | 0.120 (p 3.3e-14) |
| K | 61.04 ± 42.32 | 48.15 ± 50.65 | – | 0.420 (p 1.2e-174) |
| temperature | 25.57 ± 6.23 | 25.62 ± 5.06 | 27.11 ± 7.57 | 0.098 (p 1.5e-09) |
| humidity | 72.56 ± 22.63 | 71.48 ± 22.26 | 66.01 ± 24.01 | 0.085 (p 2.9e-07) |
| ph | 6.42 ± 0.68 | 6.47 ± 0.77 | 6.37 ± 0.81 | 0.044 (p 0.028) |
| rainfall | 114.36 ± 61.20 | 103.46 ± 54.96 | 110.21 ± 64.05 | 0.130 (p 1e-16) |

## Per-crop means of the shared variables, Kaggle file against Study 1's file

| crop | temperature Kaggle | humidity Kaggle | ph Kaggle | rainfall Kaggle | temperature Study 1 | humidity Study 1 | ph Study 1 | rainfall Study 1 |
|---|---|---|---|---|---|---|---|---|
| apple | 22.6 | 92.3 | 5.9 | 112.7 | 13.8 | 95.0 | 6.0 | 151.3 |
| banana | 27.4 | 80.4 | 6.0 | 104.6 | 26.3 | 80.1 | 6.2 | 146.1 |
| blackgram | 30.0 | 65.1 | 7.1 | 67.9 | 30.2 | 70.9 | 6.2 | 74.3 |
| chickpea | 18.9 | 16.9 | 7.3 | 80.1 | 20.1 | 19.6 | 7.1 | 54.9 |
| coconut | 27.4 | 94.8 | 6.0 | 175.7 | 26.9 | 94.8 | 6.4 | 198.7 |
| coffee | 25.5 | 58.9 | 6.8 | 158.1 | 24.9 | 60.1 | 6.5 | 198.1 |
| cotton | 24.0 | 79.8 | 6.9 | 80.4 | 27.0 | 79.8 | 7.0 | 91.6 |
| grapes | 23.8 | 81.9 | 6.0 | 69.6 | 23.0 | 85.1 | 6.3 | 64.8 |
| jute | 25.0 | 79.6 | 6.7 | 174.8 | 29.6 | 80.8 | 6.7 | 200.6 |
| kidneybeans | 20.1 | 21.6 | 5.7 | 105.9 | 20.4 | 21.6 | 6.2 | 98.3 |
| lentil | 24.5 | 64.8 | 6.9 | 45.7 | 19.8 | 69.7 | 6.9 | 57.0 |
| maize | 22.4 | 65.1 | 6.2 | 84.8 | 22.7 | 65.3 | 6.4 | 84.0 |
| mango | 31.2 | 50.2 | 5.8 | 94.7 | 29.0 | 54.0 | 6.4 | 81.6 |
| mothbeans | 28.2 | 53.2 | 6.8 | 51.2 | 29.4 | 44.6 | 4.9 | 54.6 |
| mungbean | 28.5 | 85.5 | 6.7 | 48.4 | 29.8 | 84.5 | 6.7 | 71.2 |
| muskmelon | 28.7 | 92.3 | 6.4 | 24.7 | 33.1 | 94.8 | 6.5 | 35.1 |
| orange | 22.8 | 92.2 | 7.0 | 110.5 | 19.4 | 94.8 | 6.8 | 153.0 |
| papaya | 33.7 | 92.4 | 6.7 | 142.6 | 32.4 | 94.4 | 7.0 | 146.6 |
| pigeonpeas | 27.7 | 48.1 | 5.8 | 149.5 | 23.8 | 52.0 | 6.0 | 105.2 |
| pomegranate | 21.8 | 90.1 | 6.4 | 107.5 | 27.3 | 90.0 | 6.5 | 152.7 |
| rice | 23.7 | 82.3 | 6.4 | 236.2 | 24.7 | 80.1 | 6.0 | 224.5 |
| watermelon | 25.6 | 85.2 | 6.5 | 50.8 | 29.1 | 84.7 | 6.5 | 71.7 |
