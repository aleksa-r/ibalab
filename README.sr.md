# ibalab

[![CI](https://github.com/aleksa-r/ibalab/actions/workflows/ci.yml/badge.svg)](https://github.com/aleksa-r/ibalab/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

[English](README.md) · **Srpski**

**Interpretabilni modeli iz logičkih formula.** ibalab gradi modele predviđanja čiji su ulazi nekoliko logičkih iskaza
o grupama promenljivih, na primer *"tačka rose NIJE visoka I gustina vazduha je visoka"*. Svaki iskaz važi u nekom
stepenu između 0 i 1, koji se računa Radojevićevom **interpolativnom Bulovom algebrom (IBA)**, a linearni model
ponderiše iskaze: jedan iskaz po grupi, jedna težina po iskazu. Alat podržava regresiju, binarnu, višeklasnu i
klasifikaciju sa više oznaka, kao i detekciju anomalija, na vremenskim serijama i običnim tabelama, uključujući
multimodalne podatke (slike, pokret, tekst) preko ugrađenih vektora (embeddings).

Ovaj dokument opisuje metod (§1), svaku opciju podešavanja (§2), 21 zadatak na 15 javnih skupova podataka i kako je
svaki modelovan (§3), eksperimente (§4) i njihove konačne rezultate (§5). Kako je metod razvijan, eksperiment po
eksperiment, zabeleženo je posebno u [docs/HISTORY.md](docs/HISTORY.md) (na engleskom).

SUMMARY_TODO

**Sadržaj:** [1 Metod](#1-metod) · [2 Podešavanja](#2-podešavanja) · [3 Podaci i zadaci](#3-podaci-i-zadaci) ·
[4 Eksperimenti](#4-eksperimenti) · [5 Rezultati](#5-rezultati) · [6 Korišćenje](#6-korišćenje) ·
[7 Repozitorijum](#7-repozitorijum) · [8 Literatura](#8-literatura)

## 1. Metod

```
 podaci ─► transformacije ─► grupe G₁…Gₘ ─► primarni atributi aᵢ ∈ [0,1] ─► jedna logička funkcija φₖ po grupi ─► model
          (kauzalne: razlika, (ekspertske ili  ("xᵢ je visoko", min-max ili rang;  (konjunkcija literala; njen GBP     (logička agregacija:
           z-skor, kašnjenje…) klasterovanje)   "xᵢ je oko v" po klasi;              φₖ⊗ ∈ [0,1] je jedan ulaz; iz      ŷ = w₀ + Σ wₖ φₖ⊗,
                                                ugrađeni vektori → prototipovi)      korelacija i pretragom)            ili pojačani model)
 sve što se uči (skaliranje, grupe, formule, pretraga, model) uči se samo na redovima za učenje svake podele
```

### 1.1 Interpolativna Bulova algebra

IBA je realnovrednosna realizacija konačne Bulove algebre koja čuva sve Bulove zakone (Radojević, 2000, 2008). U
Radojevićevoj notaciji:

* $\Omega=\{a_1,\dots,a_n\}$ je konačan skup **primarnih atributa**, a $BA(\Omega)$ Bulova algebra koju oni
  generišu. Svaki atribut ima vrednost $a_i(x)\in[0,1]$ za objekat $x$ (ovde: red podataka).
* Svaki element $\varphi\in BA(\Omega)$ (**logička funkcija** atributa) je disjunkcija **atoma**
  $\alpha(S)=\bigwedge_{a_i\in S}a_i\wedge\bigwedge_{a_j\in\Omega\setminus S}\neg a_j$, $S\subseteq\Omega$. Koje
  atome sadrži određuje njegova **struktura** $\sigma_\varphi(S)\in\{0,1\}$. Struktura ne zavisi od vrednosti, zbog
  čega svaki Bulov zakon (isključenje trećeg, neprotivrečnost, De Morganovi zakoni…) važi za bilo koje vrednosti u
  $[0,1]$.
* Vrednost $\varphi$ je njen **generalizovani Bulov polinom** (GBP), ispod, sa **generalizovanim proizvodom**
  $\otimes$: t-normom pod kojom svaki atom ostaje nenegativan. Običan proizvod $a\otimes b=ab$ odgovara atributima
  koji se tretiraju kao nezavisni; $a\otimes b=\min(a,b)$ odgovara atributima koji mere istu veličinu.

```math
\varphi^{\otimes}(x)=\sum_{S\subseteq\Omega}\sigma_\varphi(S)\,\alpha^{\otimes}(S)(x),\qquad \alpha^{\otimes}(S)(x)=\sum_{K\subseteq\Omega\setminus S}(-1)^{|K|}\bigotimes_{a_i\in S\cup K}a_i(x)
```

* U praksi $(\varphi\wedge\psi)^{\otimes}=\varphi^{\otimes}\otimes\psi^{\otimes}$,
  $(\neg\varphi)^{\otimes}=1-\varphi^{\otimes}$ i
  $(\varphi\vee\psi)^{\otimes}=\varphi^{\otimes}+\psi^{\otimes}-(\varphi\wedge\psi)^{\otimes}$; na primer
  $(a\wedge\neg b)^{\otimes}=a-a\otimes b$, što je pod proizvodom $a(1-b)$.
* **Logička agregacija** spaja više logičkih funkcija u jednu vrednost,
  $\mathrm{LA}=\sum_i w_i\,\varphi_i^{\otimes}$ uz $w_i\ge0$, $\sum_i w_i=1$.

### 1.2 Od podataka do primarnih atributa

Svaka promenljiva $x$ (sirova ili transformisana, §1.6) postaje primarni atribut $a$ = *"x je visoko"*, skaliran na
$[0{,}01, 0{,}99]$ samo na redovima za učenje:

* **min-max**: linearno između minimuma i maksimuma za učenje (skaliranje izvornog IBA metoda);
* **rang**: udeo vrednosti za učenje manjih od $x$ (otporno na ekstremne vrednosti).

Za klase, promenljiva može dati i *"x je oko v"*: zvonast atribut oko medijane klase $v$ na redovima za učenje, sa
robusnim rasipanjem klase kao širinom. On opisuje klase koje žive u pojasu promenljive ("pH je oko 6,5"), što *"x je
visoko"* ne može. **Ugrađeni vektor** (naučeni vektor po redu: slika neba, pokret tela, tvitovi) sažima se u nekoliko
atributa sa značenjem pre ulaska u formulu: kosinusna sličnost sa $k$ prototipova (k-sredine vektora za učenje, "nebo
liči na prototip 2"), ocena nadgledane sonde ili glavne komponente. Sirove dimenzije sa $1-x$ kao negacijom dostupne su
kao ablacija; to je ispravna algebra, ali ne kaže ništa što čitalac može da upotrebi.

### 1.3 Jedna logička funkcija po grupi

Promenljive su raspoređene u **grupe** $G_1,\dots,G_m$ (temperatura, vlažnost, električno stanje motora…), svaka sa
svojim atributima $\Omega_k$. Grupe dolaze uz svaki skup podataka (ekspertske grupe) ili se nalaze klasterovanjem
Spirmanovih korelacija redova za učenje (hijerarhijsko, spektralno, k-sredine ili VARCLUS; grupe veće od granice
ponovo se dele). Za svaku grupu metod bira jednu logičku funkciju $\varphi_k\in BA(\Omega_k)$ čitljivog oblika:
**konjunkciju najviše $L$ literala** nad različitim atributima, gde je literal atribut $a$ ili njegova negacija
$\neg a$. Sa potvrđenim atributima $A_k$ i negiranim atributima $N_k$ njen GBP je

```math
\varphi_k^{\otimes}=\sum_{K\subseteq N_k}(-1)^{|K|}\bigotimes_{a\in A_k\cup K}a \;\overset{\otimes=\cdot}{=}\;\prod_{a\in A_k}a\prod_{b\in N_k}(1-b)
```

Na primer *"deficit pritiska vodene pare je visok I brzina vetra NIJE visoka"* ima vrednost $a(1-b)$. Grupa može biti
i isključena ($\varphi_k$ ne postoji). Granica $L$ je fiksan broj ili raste sa brojem promenljivih grupe $n$
($\lceil\sqrt n\rceil$ ili $1+\lfloor\log_2 n\rfloor$). Konjunkcije drže iskaze kratkim; pod proizvodom duga konjunkcija
ima vrednosti blizu $2^{-L}$ i nosi malo signala, pa $L$ ostaje malo.

### 1.4 Pronalaženje formula

* **Početna formula iz korelacija na učenju**: za svaku grupu literal najjače povezan sa ciljem (Spirmanova
  korelacija; korelacioni odnos za klase), zatim dodatni literali dok veza konjunkcije raste bar za 2 %.
* **Pretraga**: diskretna **veštačka kolonija pčela** (ABC; Karaboga, 2005) poboljšava formule svih grupa odjednom.
  Zaposlene pčele probaju jedan potez po skupu formula (dodavanje, uklanjanje, negacija ili zamena literala, ili
  uključivanje/isključivanje grupe), posmatrači se usmeravaju na bolje skupove, izviđači ponovo pokreću skupove koji su
  prestali da se poboljšavaju, blizu početnog. Skup formula se ocenjuje gubitkom linearnog modela na **unutrašnjim
  preklopima redova za učenje**, pomnoženim sa $(1+\lambda\cdot\text{broj literala})$, $\lambda=0{,}002$; budžet broji
  različite skupove formula (podrazumevano 400). Slučajna pretraga sa istim budžetom je kontrola.
* Drugi počeci: slučajna, prazna (pretraga gradi formule), ručna, ili formule koje predloži jezički model samo iz
  opisa promenljivih (nikad iz podataka), sačuvane jednom u [`priors/`](priors).
* **Više klasa**: svaka klasa dobija svoj skup formula (ta klasa protiv ostalih). **Više oznaka**: svaka oznaka je
  binarni model sa svojim skupom formula, na istim podelama.

### 1.5 Model iznad formula: logička agregacija

Čitljivi model je linearni model nad vrednostima GBP,

```math
\hat y=w_0+\sum_{k=1}^{m}w_k\,\varphi_k^{\otimes}(x)
```

(ridž regresija za brojeve, logistička regresija za klase, po jedna ocena za svaku klasu kod više klasa). To je
uopštena logička agregacija: težine su slobodne i sa znakom umesto konveksnih, pa iskaz može da podigne ili spusti
predviđanje, a težina čiji znak protivreči značenju iskaza je vidljiva. **Doprinos** iskaza jednom predviđanju je
$w_k$ puta njegova standardizovana vrednost. Sa **logaritamskom vezom** model vidi $\log\varphi_k^{\otimes}$: proizvod
literala postaje zbir logaritama stepena, koji linearni model ponderiše kao ocenu naivnog Bajesa. LightGBM ili XGBoost
mogu zameniti linearni model; na nekim zadacima predviđaju nešto bolje, ali se ne mogu čitati kao jedna težina po
iskazu.

### 1.6 Transformacije i evaluacija bez curenja informacija

* **Transformacije** se računaju kauzalno (red $t$ koristi samo redove do $t$) i nikad preko granice bloka
  (eksperimenta, dana, akcije): promena u odnosu na pre `lag` redova, z-skor prema poslednjih `window` redova, vrednost
  sa kašnjenjem, pokretni prosek ili standardna devijacija, $\log(1+x)$. Izvedena promenljiva ostaje u grupi svoje
  promenljive. Recept može biti fiksan ili se bira po grupi na unutrašnjim preklopima.
* **Zadržani deo.** Završni deo svakog skupa podataka čuva se po strani: poslednjih 15 % vremenske serije, poslednji
  blokovi blokovskog skupa, stratifikovanih 15 % tabele ili test skup samog skupa podataka. Koristi se jednom po
  postavci (**potvrda**).
* **Razvojne podele** ostatka odlučuju o svemu ostalom: unapred kroz vreme sa rastućim prozorom za vremenske serije,
  sa razmakom od onoliko redova koliko oznaka gleda unapred, celi blokovi za blokovske podatke, stratifikovani preklopi
  za tabele. **Unutrašnji preklopi** slede ista pravila unutar redova za učenje i služe samo pretrazi i izboru
  transformacija. **Klizni prozori** dele zadržani deo na tri uzastopna prozora, svaki učen na svemu pre njega.
* **Upareni testovi** porede dve postavke na istim test redovima: intervali poverenja blokovskim butstrepom,
  Diebold–Mariano testovi sa HAC varijansom i Nadeau–Bengio korigovani t-testovi preko razvojnih podela.

## 2. Podešavanja

Jedan YAML fajl opisuje celu studiju; svaka opcija ima podrazumevanu vrednost, pa minimalna studija traži samo `data`
i `task`. Aplikacija piše isti fajl.

```yaml
name: jena-frost
data: {source: jena}
task: {kind: binary}                              # mraz u narednih 24 h
transforms: {default: [raw, diff], select: auto}  # recept se bira po grupi
groups: {mode: auto, method: hierarchical}        # klasterovane grupe
iba: {scaler: minmax, max_literals: 2, init: correlation, search: abc, budget: 400}
estimator: {name: linear}
evaluation: {stage: development, n_splits: 4}
```

| opcija | vrednosti (prva je podrazumevana) | značenje |
|---|---|---|
| `data.source` | `occupancy`, `jena`, `ett`, `ett2`, `beijing`, `skab`, `smd`, `appliances`, `crop`, `drybean`, `skippd`, `dsads`, `stocknet`, `emotions`, `yeast`, `csv` | ugrađeni skup podataka ili vaš CSV (`params: {path, target, kind, time_column, block_column, …}`) |
| `data.max_rows` | nema / broj | zadržava poslednje redove (vremenska serija) ili stratifikovani uzorak |
| `task.kind` | `regression`, `binary`, `multiclass`, `anomaly`, `multilabel` | šta se predviđa; metrika RMSE, log gubitak, log gubitak, PR-AUC, prosečan log gubitak po oznakama |
| `task.target` | podrazumevani cilj skupa | ciljna kolona |
| `task.horizon` | 0 | cilj se predviđa toliko redova unapred (vremenska serija) |
| `task.target_transform` | `level`, `change` | predviđa se vrednost ili njena promena u odnosu na sada |
| `task.threshold_quantile` | nema / 0–1 | binarni zadatak iz numeričkog cilja: 1 iznad ovog kvantila na učenju |
| `task.labels` | oznake skupa | 0/1 kolone zadatka sa više oznaka |
| `transforms.default` | `[raw]`; bilo šta od `raw`, `diff`, `zscore`, `lag`, `rolling_mean`, `rolling_std`, `log` | izvedene promenljive za svaku kolonu |
| `transforms.windows`, `lags` | `[24]`, `[1]` | prozor z-skora i pokretnih statistika; kašnjenje za `lag` i `diff` |
| `transforms.per_group` | `{}` | recept za imenovane grupe |
| `transforms.select` | nema, `auto` | svaka grupa bira recept iz `candidates` na unutrašnjim preklopima |
| `groups.mode` | `source`, `manual`, `auto`, `single`, `none` | ekspertske grupe, vaše, klasterovanje, jedna grupa, jedna promenljiva po grupi |
| `groups.method` | `hierarchical`, `spectral`, `kmeans`, `varclus` | klasterovanje korelacija na učenju |
| `groups.k`, `k_range` | `auto`, `[2, 12]` | broj grupa ili njegov opseg za procenu (silueta / sopstveni procep / Kajzerovo pravilo) |
| `groups.max_group_size` | 8 | veći klasteri ponovo se dele |
| `groups.include`, `exclude` | sve | grupe (i ugrađeni vektori `emb:<ime>`) koje se koriste ili izostavljaju |
| `embeddings.mode` | `prototype`, `probe`, `pca`, `raw`, `exclude` | kako ugrađeni vektor postaje atributi |
| `embeddings.n_components` | 4 | prototipovi / komponente |
| `iba.scaler` | `rank`, `minmax` | kako se meri "x je visoko" |
| `iba.tnorm` | `product`, `minimum` | generalizovani proizvod ⊗ |
| `iba.max_literals` | 2; broj, `sqrt`, `log2` | granica literala $L$ po formuli |
| `iba.init` | `correlation`, `random`, `empty`, `manual`, `llm` | početna formula (`manual_formula`, `llm_formula_file`) |
| `iba.search` | `none`, `abc`, `random` | pretraga formula |
| `iba.budget`, `colony`, `literal_penalty` | 400, 16, 0,002 | broj različitih ocenjenih skupova formula, veličina kolonije, $\lambda$ |
| `iba.per_class` | false | skup formula po klasi (više klasa) |
| `iba.about` | false | dodaje atribute "x je oko v" po klasi |
| `iba.link` | `identity`, `log` | u model ulaze vrednosti formula ili njihovi logaritmi |
| `iba.seed` | 0 | seme početka, pretrage i klasterovanja |
| `iba.representation` | `iba`; `raw`, `lasso`, `pca`, `group_pca`, `raw_about` | IBA formule ili reprezentacija za poređenje (dole) |
| `estimator.name` | `linear`; `lightgbm`, `xgboost`, `isolation_forest`, `ebm`, `ebm_full`, `tree`, `rulefit`, `symreg` | model iznad; `params` prenosi njegova podešavanja |
| `evaluation.stage` | `development`, `confirmation`, `rolling` | podele razvojnog dela, zadržani deo, ili zadržani deo u `windows` prozora |
| `evaluation.n_splits`, `repeats`, `inner_splits` | 4, 1, 3 | razvojne podele, ponavljanja stratifikovanih preklopa, unutrašnji preklopi |
| `evaluation.test_fraction`, `seed` | 0,15, 0 | udeo zadržanog dela (osim ako izvor ima svoj test skup); seme podela |

**Modeli za poređenje** prolaze kroz isti tok, na istim podelama i istim promenljivama (kolone izabranih grupa sa
njihovim transformacijama i ugrađeni vektori kao sirove dimenzije): `iba.representation: raw` sa linearnim modelom,
LightGBM, XGBoost, mašinom objašnjivog pojačavanja (EBM; `ebm`: 4 vreće i 10 interakcija; `ebm_full`: podrazumevano
u biblioteci interpret), stablom odlučivanja (`tree`), RuleFit-om (`rulefit`) ili simboličkom regresijom (`symreg`,
gplearn); `lasso` (L1 izbor, pa linearni model); `pca` i `group_pca` (jedna komponenta po grupi); i za više klasa
`raw_about` (linearni model nad istim atributima "oko" koje koriste formule, bez formula). Instaliraju se sa
`pip install -e ".[baselines]"`.

## 3. Podaci i zadaci

### 3.1 Zadaci

Dvadeset jedan zadatak na petnaest javnih skupova podataka. Svaki domen ima **prvi skup podataka**, na kome su
postavke podešavane, i gde je postojao **drugi skup podataka** koji nije učestvovao ni u jednom izboru (ETTh1 → ETTh2,
Jena → Peking, SKAB → SMD, zauzetost → potrošnja uređaja, usevi → Dry Bean). StockNet (finansije sa tvitovima) i dva
skupa sa više oznaka dodati su kao posebni testovi. Oznaka zadatka je ime koje se koristi u svim tabelama rezultata.
Tabelu iz podataka pravi [`scripts/task_table.py`](scripts/task_table.py).

<!-- tasks:start -->
| zadatak | domen | skup podataka | predviđa | metrika | redova razvoj / zadržano | ulazi (grupe) | zadržano po | eksperimenti |
|---|---|---|---|---|---|---|---|---|
| ett_change | energetika | transformator ETTh1 | promena temperature ulja za 6 h | RMSE ↓ | 14.795 / 2.613 | 11 (5) | poslednji period | E0–E10, E12–E14, E17, E19 |
| ett_rise | energetika | transformator ETTh1 | veliki rast temperature ulja (gornjih 20%) | log gubitak ↓ | 14.795 / 2.613 | 11 (5) | poslednji period | E0–E10, E12–E14, E17, E19 |
| ett2_change | energetika | transformator ETTh2 | promena temperature ulja za 6 h | RMSE ↓ | 14.795 / 2.613 | 11 (5) | poslednji period | E13, E15, E17 |
| ett2_rise | energetika | transformator ETTh2 | veliki rast temperature ulja (gornjih 20%) | log gubitak ↓ | 14.795 / 2.613 | 11 (5) | poslednji period | E13, E15, E17 |
| jena_change | meteorologija | stanica Jena | promena temperature za 6 h | RMSE ↓ | 59.505 / 10.506 | 19 (5) | poslednji period | E0–E10, E12–E14, E17, E19 |
| jena_frost | meteorologija | stanica Jena | mraz u narednih 24 h | log gubitak ↓ | 59.505 / 10.506 | 19 (5) | poslednji period | E0–E10, E12–E14, E17, E19 |
| beijing_change | meteorologija | Peking, Aotizhongxin | promena temperature za 6 h | RMSE ↓ | 29.760 / 5.256 | 17 (6) | poslednji period | E13, E15, E17 |
| beijing_frost | meteorologija | Peking, Aotizhongxin | mraz u narednih 24 h | log gubitak ↓ | 29.760 / 5.256 | 17 (6) | poslednji period | E13, E15, E17 |
| skab | industrijske anomalije | SKAB, pumpa i ventili | anomalno očitavanje | PR-AUC ↑ | 6.751 / 1.178 | 8 (4) | neviđeni eksperimenti | E0–E10, E12–E14, E17, E19 |
| smd | industrijske anomalije | SMD, server machine-1-1 | anomalno očitavanje | PR-AUC ↑ | 24.207 / 4.272 | 32 (1) | poslednji period | E13, E15, E17 |
| occupancy | zgrade | Zauzetost kancelarije (UCI) | prostorija je zauzeta | log gubitak ↓ | 8.143 / 12.417 | 8 (4) | dva zadata test perioda | E0–E10, E12–E14, E17, E19 |
| appliances_change | zgrade | Potrošnja uređaja (UCI) | promena potrošnje u narednom satu | RMSE ↓ | 16.759 / 2.959 | 30 (12) | poslednji period | E13, E15, E17 |
| appliances_spike | zgrade | Potrošnja uređaja (UCI) | veliki rast potrošnje (gornjih 20%) | log gubitak ↓ | 16.759 / 2.959 | 30 (12) | poslednji period | E13, E15, E17 |
| crop | poljoprivreda | Preporuka useva | koji od 22 useva odgovara parceli | log gubitak ↓ | 1.870 / 330 | 7 (2) | stratifikovani uzorak | E0–E10, E12–E14, E17, E19, E16 |
| drybean | poljoprivreda | Dry Bean (UCI) | koja od 7 sorti pasulja | log gubitak ↓ | 11.569 / 2.042 | 16 (3) | stratifikovani uzorak | E13, E15, E17 |
| dsads | aktivnost, multimodalno | DSADS, 5 IMU senzora + vektor pokreta | koja od 19 aktivnosti | log gubitak ↓ | 6.840 / 2.280 | 90 + 16 ugrađeni vektor (15 + emb) | neviđene osobe | E0–E10, E12–E14, E17, E19, E16 |
| skippd | solarna energija, multimodalno | SKIPP'D slike neba + vreme | snaga panela 15 min unapred | RMSE ↓ | 10.616 / 1.773 | 18 + 64 ugrađeni vektor (4 + emb) | neviđeni dani | E0–E10, E12–E14, E17, E19 |
| stocknet_up | finansije, tekst | StockNet: 88 akcija + tvitovi | akcija sutra zatvara više | log gubitak ↓ | 22.883 / 3.720 | 14 + 32 ugrađeni vektor (7 + emb) | test period iz rada | E11, E17 |
| stocknet_size | finansije, tekst | StockNet: 88 akcija + tvitovi | veličina sutrašnje promene | RMSE ↓ | 37.834 / 5.568 | 14 + 32 ugrađeni vektor (7 + emb) | test period iz rada | E11, E17 |
| emotions | više oznaka | Emocije u muzici (MULAN) | koje od 6 emocija pesma nosi | log gubitak ↓ | 504 / 89 | 72 (9) | stratifikovani uzorak | E17, E18 |
| yeast | više oznaka | Geni kvasca (MULAN) | koje od 14 funkcija gena | log gubitak ↓ | 2.054 / 363 | 103 (1) | stratifikovani uzorak | E17, E18 |
<!-- tasks:end -->

| izvor | skup podataka | licenca |
|---|---|---|
| `ett`, `ett2` | [ETDataset](https://github.com/zhouhaoyi/ETDataset) električni transformatori, po satu (Zhou i dr., AAAI 2021) | CC BY-ND 4.0 |
| `jena` | meteorološka stanica Jena (MPI-BGC), po satu 2009–16 | slobodno za istraživanje |
| `beijing` | [Beijing multi-site air quality](https://archive.ics.uci.edu/dataset/501) (UCI), stanica Aotizhongxin | CC BY 4.0 |
| `skab` | [SKAB](https://github.com/waico/SKAB), probni sistem pumpe i ventila (Skoltech) | GPL-3.0 |
| `smd` | [Server Machine Dataset](https://github.com/NetManAIOps/OmniAnomaly) (OmniAnomaly), machine-1-1 | MIT |
| `occupancy` | [Occupancy detection](https://archive.ics.uci.edu/dataset/357) (UCI) | CC BY 4.0 |
| `appliances` | [Appliances energy prediction](https://archive.ics.uci.edu/dataset/374) (UCI) | CC BY 4.0 |
| `crop` | preporuka useva (hranljive materije zemljišta i klima), kopija na Hugging Face | nije navedena |
| `drybean` | [Dry Bean](https://archive.ics.uci.edu/dataset/602) (UCI) | CC BY 4.0 |
| `dsads` | [Daily and sports activities](https://archive.ics.uci.edu/dataset/256) (UCI) + vektor pokreta | CC BY 4.0 |
| `skippd` | SKIPP'D (Stanford) slike neba + snaga panela + vremenska prognoza, preko [skycast](https://github.com/aleksa-r/skycast) | CC BY 4.0 |
| `stocknet` | [StockNet](https://github.com/yumoxu/stocknet-dataset) cene i tvitovi (Xu i Cohen, ACL 2018) + FinBERT / BGE vektori | MIT |
| `emotions`, `yeast` | [MULAN skupovi sa više oznaka](https://mulan.sourceforge.net/datasets-mlc.html) | za istraživanje |
| `csv` | vaš fajl | vaša |

Svi se preuzimaju pri prvoj upotrebi (keš u `~/.cache/ibalab`) osim multimodalnih okvira i StockNet-a, koji dolaze uz
paket. Vektori slika neba i pokreta potiču iz modela naučenih u srodnim projektima
[skycast](https://github.com/aleksa-r/skycast) (CNN za slike neba) i [motionprint](https://github.com/aleksa-r/motionprint)
(VAE za pokret), samo na podacima izvan redova korišćenih ovde ([`scripts/build_multimodal.py`](scripts/build_multimodal.py));
vektori tvitova su FinBERT i BGE-small rečenični vektori, svedeni glavnim komponentama naučenim pre test perioda
([`scripts/build_stocknet.py`](scripts/build_stocknet.py)).

### 3.2 Kako je modelovan svaki zadatak

Svaki zadatak modeluje se na isti način, sa tri IBA postavke i modelima za poređenje, sve na istim podelama:

* **IBA podrazumevani**: atributi po rangu, ekspertske grupe, najviše dva literala, bez pretrage, linearni model.
* **IBA čitljivi**: jedna formula po grupi pod linearnim modelom. Na prvih devet zadataka **podešen** je u razvoju
  (E9, E10, E16: svaka kombinacija skaliranja atributa, grupisanja, granice literala, transformacija, modela iznad i
  pretrage); na drugim skupovima i zadacima sa više oznaka to je **jedan recept zadat unapred** (min-max atributi,
  granica literala $\lceil\sqrt n\rceil$, transformacije birane po grupi, formule po klasi sa atributima "oko" i
  logaritamskom vezom za klase, klasterovane grupe gde skup nema imenovane grupe); na StockNet-u to je postavka izabrana
  u njegovom razvoju (E11).
* **IBA najbolji**: najbolja razvojna postavka bilo koje vrste; može koristiti jednu promenljivu po grupi ili pojačani
  model iznad, pa nije uvek čitljiva.
* **Modeli za poređenje** na istim promenljivama. Na prvih devet zadataka podešeni su na istim razvojnim podelama
  (E19: recept transformacija × glavni hiperparametri); drugde zadržavaju standardna podešavanja, kao i IBA recept.

Tabela navodi šta je potvrđeno na zadržanom delu ([`scripts/setup_table.py`](scripts/setup_table.py) je čita iz
specifikacija eksperimenata).

<!-- setups:start -->
<!-- setups:end -->

## 4. Eksperimenti

Svaki eksperiment je YAML specifikacija u [`experiments/`](experiments) koja se razvija u skupove podataka × varijante
× semena; izvršilac ih pokreće paralelno, nastavlja posle prekida i preskače završene studije po otisku njihove
konfiguracije. Svaki ima izveštaj u [`docs/results/`](docs/results) (na engleskom) sa uparenim testovima na istim test
redovima.

```bash
python -m ibalab.experiments run experiments/E12_confirmation.yaml --jobs 4
python -m ibalab.experiments report experiments/E12_confirmation.yaml   # -> docs/results/E12_confirmation_confirmation.md
```

Konačni rezultati počivaju na ovim eksperimentima:

| oznaka | faza | šta radi | izveštaj |
|---|---|---|---|
| E9, E16 | razvoj | Podešava IBA postavku po zadatku na prvih devet zadataka: svaka kombinacija skaliranja atributa (2) × grupisanja (ekspertske, jedna po promenljivoj, četiri metoda klasterovanja) × granice literala (3) × modela iznad (3) × transformacija ili načina ugrađenih vektora; za više klasa i atributi "oko" i logaritamska veza | [E9](docs/results/E9_tuning_summary.md), [E16](docs/results/E16_multiclass_tuning_development.md) |
| E10 | razvoj | Uzima tri najbolje čitljive postavke i najbolju ukupno po zadatku; dodaje pretragu kolonijom pčela (3 semena), transformacije birane po grupi i početak iz jezičkog modela | [E10](docs/results/E10_search_development.md) |
| E19 | razvoj | Podešava modele za poređenje na istim podelama: recept transformacija × glavni hiperparametri | [E19](docs/results/E19_baseline_tuning_summary.md) |
| E12 | potvrda | Izabrane IBA postavke i modeli za poređenje (podešeni i standardni) na zadržanom delu prvih devet zadataka | [E12](docs/results/E12_confirmation_confirmation.md) |
| E15 | razvoj, potvrda | Drugi skupovi (ETTh2, Peking, SMD, potrošnja uređaja, Dry Bean): jedan recept zadat pre nego što su viđeni | [E15](docs/results/E15_second_datasets_confirmation_confirmation.md) |
| E11 | razvoj, potvrda | StockNet: cene i tvitovi (brojevi, FinBERT sentiment, FinBERT i BGE vektori kao prototipovi) | [E11](docs/results/E11_stocknet_confirmation.md), [poređenje](docs/results/E11_stocknet_baselines_confirmation.md) |
| E18 | razvoj, potvrda | Zadaci sa više oznaka (Emotions, Yeast) binarnom relevantnošću | [E18](docs/results/E18_multilabel_confirmation_confirmation.md) |
| E13 | klizni prozori | Potvrđene postavke na tri uzastopna prozora zadržanog dela umesto jednog | [E13](docs/results/E13_rolling_summary.md) |
| E14 | potvrda | Deset semena pretrage, na dve mašine | [E14](docs/results/E14_seeds_confirmation.md) |
| E17 | razvoj | Merena interpretabilnost: veličina, stabilnost kroz podele i semena, vernost | [E17](docs/results/E17_interpretability.md) |

Eksperimenti E0–E8 odredili su prvi dizajn, jedan izbor po jedan, i opisani su sa svojim rezultatima u
[docs/HISTORY.md](docs/HISTORY.md).

## 5. Rezultati

<!-- results:start -->
RESULTS_TODO
<!-- results:end -->

## 6. Korišćenje

### Instalacija

```bash
git clone https://github.com/aleksa-r/ibalab && cd ibalab
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[app]"         # dodajte ,baselines za modele za poređenje, ,llm za jezički model, ,dev za testove
```

### Python

```python
from ibalab import StudyConfig, run_study

cfg = StudyConfig.from_dict({
    "data": {"source": "occupancy"},
    "task": {"kind": "binary"},
    "iba": {"scaler": "minmax", "search": "abc", "budget": 200},
})
res = run_study(cfg)
print(res.metrics)                       # log_loss, roc_auc, ...
print(res.splits[-1].info["formula"])    # {'light': 'Light high', 'air': 'CO2 high', ...}
```

### Komandna linija

```bash
ibalab sources                                   # ugrađeni skupovi podataka
ibalab run configs/studies/occupancy.yaml        # metrike i formule po podeli
ibalab run configs/studies/occupancy.yaml --stage confirmation
```

### Aplikacija

```bash
streamlit run app/streamlit_app.py
```

Aplikacija gradi model korak po korak (podaci i zadatak, grupe, transformacije, atributi i formule, model i
evaluacija), objašnjava svaku opciju iza dugmeta ℹ️ i ceo metod na kartici *Vodič*, i dostupna je na engleskom i
srpskom (izbor na vrhu bočnog menija). Prikazuje iskaz svake grupe kao rečenicu, kao logičku funkciju i kao njen GBP,
objašnjava pojedinačna predviđanja, poredi postavku sa drugim modelima i izvozi je kao YAML.
[docs/DEMO.sr.md](docs/DEMO.sr.md) prolazi kroz nju na vašem CSV fajlu.

### Apriorne formule jezičkog modela (opciono)

```bash
pip install -e ".[llm]"
echo "ANTHROPIC_API_KEY=..." > .env            # nikad se ne komituje
ibalab elicit --source jena --kind binary --out priors/jena_frost.yaml
```

Model dobija samo naslov skupa, cilj i opis svake promenljive, nikad vrednosti. Odgovor se čuva sa hešom upita i
utroškom tokena, a `iba.init: llm` kreće od njega; eksperimenti čitaju sačuvane fajlove i nikad ne pozivaju API.

### Testovi

```bash
pip install -e ".[dev,baselines]"
ruff check . && pytest -q
```

## 7. Repozitorijum

| putanja | sadržaj |
|---|---|
| [`src/ibalab/`](src/ibalab) | biblioteka: `algebra.py` (atributi, GBP), `formula.py`, `search.py` (ABC), `grouping.py`, `features.py` (transformacije), `embeddings.py`, `estimators.py`, `evaluation.py` (podele, metrike, testovi), `pipeline.py`, `experiments.py`, `data/sources.py` |
| [`app/`](app) | Streamlit aplikacija i njeni tekstovi na engleskom i srpskom |
| [`experiments/`](experiments) | specifikacije eksperimenata |
| [`docs/results/`](docs/results) | izveštaj svakog eksperimenta, [direktno poređenje](docs/results/HEAD_TO_HEAD.md) |
| [`docs/HISTORY.md`](docs/HISTORY.md) | kako je metod razvijan (E0–E19) |
| [`docs/DESIGN.md`](docs/DESIGN.md) | softverski dizajn |
| [`docs/DEMO.sr.md`](docs/DEMO.sr.md) | aplikacija na vašem CSV fajlu, korak po korak |
| [`scripts/`](scripts) | generatori specifikacija, skripte za tabele i slike, priprema podataka |
| [`configs/studies/`](configs/studies) | primeri studija |
| [`priors/`](priors) | sačuvane formule jezičkog modela |

## 8. Literatura

- D. Radojević, *[0,1]-valued logic: A natural generalization of Boolean logic*, Yugoslav Journal of Operations
  Research 10(2), 185–216, 2000.
- D. Radojević, *Interpolative realization of Boolean algebra as a consistent frame for gradation and/or fuzziness*,
  u Forging New Frontiers: Fuzzy Pioneers II, Springer, 2008.
- D. Radojević, *Logical aggregation based on interpolative Boolean algebra*, Mathware & Soft Computing 15(1),
  125–141, 2008.
- D. Karaboga, *An idea based on honey bee swarm for numerical optimization*, tehnički izveštaj TR06, Erciyes
  University, 2005.
- Ovaj paket uopštava metod iz [iba-interpretable](https://github.com/aleksa-r/iba-interpretable), koji je IBA formule
  primenio na finansijsko predviđanje.

## Licenca

Apache-2.0. Skupovi podataka zadržavaju svoje licence (§3.1).
