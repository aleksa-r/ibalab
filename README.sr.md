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

**Ukratko.**

* **Metod.** Svaka grupa promenljivih dobija jedan kratak logički iskaz, konjunkciju nekoliko literala kao što su
  *"x je visoko"*, *"x NIJE visoko"* ili *"x je oko v"*, čiji je stepen istinitosti u [0, 1] njegov generalizovani Bulov
  polinom; linearni model ponderiše iskaze (§1). Predviđanje se objašnjava sa nekoliko iskaza i njihovim težinama.
* **Tačnost na 21 zadatku sa zadržanim delom** (§5). Čitljivi model je otprilike tačan kao linearni model na svim
  promenljivama (bolji na 12 zadataka, lošiji na 9, medijana razlike +0,2 %), bolji od nepodešenog IBA modela na 17
  i bolji od podešenog stabla odlučivanja, RuleFit-a, simboličke regresije i EBM-a na većini zadataka. Laso i
  pojačana stabla su tačniji za medijanu od 2–3 %, a za mnogo više tamo gde je signal u pragovima i interakcijama.
* **Čitljivost, izmerena** (§5.4). Za jedan cilj čitljivi model se čita kao medijana od 8 literala, manje od
  ulaza, listova, pravila ili čvorova drugih interpretabilnih modela (13–30), a iskaz kojem daje najveću težinu je
  onaj na koji se najviše oslanja u 74 % podela. Sa jednim skupom formula po klasi postaje dug (130 literala na crop).
* **Slabe tačke** (§5.6, §5.7). Sa atributima "oko" i logaritamskom vezom previše je siguran na ljudima koje nije
  video (DSADS); recept utvrđen unapred zaostaje za linearnim modelom na novim skupovima podataka; a njegove formule
  se menjaju od podele do podele više nego promenljive koje koriste.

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
| `estimator.params` | `{}` | podešavanja modela, npr. `C` (logistička regresija), `lasso_C` (kazna za `representation: lasso` kod klasa), `max_depth`, `min_samples_leaf` (stablo), `num_leaves`, `max_depth`, `learning_rate`, `n_estimators` (LightGBM, XGBoost), `max_rules` (RuleFit), `parsimony_coefficient` (SR) |
| `evaluation.stage` | `development`, `confirmation`, `rolling` | podele razvojnog dela, zadržani deo, ili zadržani deo u `windows` prozora |
| `evaluation.n_splits`, `repeats`, `inner_splits` | 4, 1, 3 | razvojne podele, ponavljanja stratifikovanih preklopa, unutrašnji preklopi |
| `evaluation.test_fraction`, `seed` | 0,15, 0 | udeo zadržanog dela (osim ako izvor ima svoj test skup); seme podela |

**Modeli za poređenje** prolaze kroz isti tok, na istim podelama i istim promenljivama (kolone izabranih grupa sa
njihovim transformacijama i ugrađeni vektori kao sirove dimenzije): `iba.representation: raw` sa linearnim modelom,
LightGBM, XGBoost, mašinom objašnjivog pojačavanja (EBM; `ebm`: 4 vreće i 10 interakcija; `ebm_full`: podrazumevano u
biblioteci interpret), stablom odlučivanja (`tree`; dubina 4 i 50 redova po listu ako nije podešeno), RuleFit-om
(`rulefit`; 30 pravila ako nije podešeno) ili simboličkom regresijom (`symreg`: gplearn, 1.000 programa kroz 20
generacija, učen na najviše 5.000 redova za učenje); `lasso` (L1 izbor, pa linearni model); `pca` i `group_pca` (jedna
komponenta po grupi); i za više klasa `raw_about` (linearni model nad istim atributima "oko" koje koriste formule, bez
formula). Instaliraju se sa `pip install -e ".[baselines]"`.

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
| crop | poljoprivreda | Preporuka useva | koji od 22 useva odgovara parceli | log gubitak ↓ | 1.870 / 330 | 7 (2) | stratifikovani uzorak | E0–E10, E12–E14, E16, E17, E19 |
| drybean | poljoprivreda | Dry Bean (UCI) | koja od 7 sorti pasulja | log gubitak ↓ | 11.569 / 2.042 | 16 (3) | stratifikovani uzorak | E13, E15, E17 |
| dsads | aktivnost, multimodalno | DSADS, 5 IMU senzora + vektor pokreta | koja od 19 aktivnosti | log gubitak ↓ | 6.840 / 2.280 | 90 + 16 ugrađeni vektor (15 + emb) | neviđene osobe | E0–E10, E12–E14, E16, E17, E19 |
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
| zadatak | čitljivi IBA (potvrđen) | najbolji IBA ukupno (potvrđen) | modeli za poređenje |
|---|---|---|---|
| ett_change | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linear | jedna promenljiva po grupi; rang; ≤3 literala; raw+diff+zscore; bez pretrage; xgboost | lasso (raw+diff); LightGBM (raw+diff+zscore; leaves 7, lr 0.03, trees 200); linear (raw); RuleFit (raw+diff+zscore; rules 30); SR (raw; parsimony 0.001); tree (raw+diff+zscore; depth 3, leaf 20); XGBoost (raw+diff+zscore; depth 3, lr 0.03, trees 200) |
| ett_rise | grupe: hierarchical; rang; ≤3 literala; raw+diff+zscore; bez pretrage; linear | jedna promenljiva po grupi; min-max; ≤3 literala; raw+diff+zscore; bez pretrage; linear | lasso (raw+diff+zscore; C 0.01); LightGBM (raw+diff+zscore; leaves 7, lr 0.03, trees 200); linear (raw+diff; C 0.1); RuleFit (raw+diff; rules 60); SR (raw+diff+zscore; parsimony 0.0005); tree (raw+diff+zscore; depth 3, leaf 100); XGBoost (raw+diff+zscore; depth 3, lr 0.03, trees 200) |
| jena_change | grupe: varclus; min-max; ≤√n literala; raw+diff; ABC pretraga (3 semena); linear | jedna promenljiva po grupi; rang; ≤√n literala; raw+diff; bez pretrage; lightgbm | lasso (raw+diff+zscore); LightGBM (raw+diff+zscore; leaves 31, lr 0.03, trees 600); linear (raw+diff+zscore); RuleFit (raw+diff+zscore; rules 60); SR (raw; parsimony 0.003); tree (raw+diff; depth 6, leaf 100); XGBoost (raw+diff+zscore; depth 6, lr 0.03, trees 600) |
| jena_frost | grupe: hierarchical; min-max; ≤2 literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linear | jedna promenljiva po grupi; min-max; ≤√n literala; raw+diff+zscore; ABC pretraga (3 semena); linear | lasso (raw+diff+zscore; C 0.2); LightGBM (raw+diff; leaves 7, lr 0.03, trees 200); linear (raw+diff+zscore; C 0.1); RuleFit (raw; rules 60); SR (raw; parsimony 0.0005); tree (raw+diff; depth 4, leaf 20); XGBoost (raw+diff+zscore; depth 3, lr 0.03, trees 200) |
| skab | ekspertske grupe; rang; ≤3 literala; raw; bez pretrage; linear | jedna promenljiva po grupi; min-max; ≤3 literala; raw+rolling_std+diff; bez pretrage; lightgbm | lasso (raw; C 0.01); LightGBM (raw+rolling_std+diff; leaves 7, lr 0.03, trees 200); linear (raw; C 0.1); RuleFit (raw+rolling_std+diff; rules 30); SR (raw; parsimony 0.003); tree (raw+rolling_std+diff; depth 6, leaf 100); XGBoost (raw+rolling_std+diff; depth 3, lr 0.03, trees 200) |
| occupancy | ekspertske grupe; min-max; ≤3 literala; raw+diff; bez pretrage; linear | ekspertske grupe; min-max; ≤√n literala; raw; bez pretrage; xgboost | lasso (raw; C 0.05); LightGBM (raw; leaves 31, lr 0.03, trees 600); linear (raw; C 10); RuleFit (raw; rules 30); SR (raw; parsimony 0.0005); tree (raw+diff; depth 3, leaf 20); XGBoost (raw+diff; depth 3, lr 0.03, trees 600) |
| crop | grupe: kmeans; min-max + 'oko'; ≤4 literala; raw; po klasi; bez pretrage; linear, log veza | grupe: kmeans; min-max + 'oko'; ≤4 literala; raw; po klasi; bez pretrage; linear, log veza | lasso (raw+log; C 0.05); LightGBM (raw; leaves 7, lr 0.03, trees 600); linear (raw+log; C 10); tree (raw; depth 6, leaf 20); XGBoost (raw; depth 3, lr 0.1, trees 200) |
| skippd | ekspertske grupe; min-max; ≤2 literala; raw; ugrađeni vektori: prototype; ABC pretraga (3 semena); početak iz jezičkog modela; linear | ekspertske grupe; min-max; ≤2 literala; raw; ugrađeni vektori: prototype; ABC pretraga (3 semena); početak iz jezičkog modela; linear | lasso (raw); LightGBM (raw; leaves 7, lr 0.03, trees 200); linear (raw); RuleFit (raw; rules 30); SR (raw; parsimony 0.001); tree (raw; depth 6, leaf 100); XGBoost (raw; depth 3, lr 0.03, trees 200) |
| dsads | grupe: kmeans; min-max + 'oko'; ≤√n literala; raw; ugrađeni vektori: prototype; po klasi; bez pretrage; linear, log veza | grupe: kmeans; min-max + 'oko'; ≤√n literala; raw; ugrađeni vektori: prototype; po klasi; bez pretrage; linear, log veza | lasso (raw; C 0.2); LightGBM (raw; leaves 7, lr 0.1, trees 600); linear (raw; C 0.1); tree (raw; depth 6, leaf 100); XGBoost (raw; depth 3, lr 0.03, trees 600) |
| ett2_change | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linear | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linear | standardna podešavanja |
| ett2_rise | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linear | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linear | standardna podešavanja |
| beijing_change | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linear | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linear | standardna podešavanja |
| beijing_frost | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linear | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linear | standardna podešavanja |
| smd | grupe: varclus; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linear | grupe: varclus; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linear | standardna podešavanja |
| appliances_change | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linear | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linear | standardna podešavanja |
| appliances_spike | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linear | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linear | standardna podešavanja |
| drybean | ekspertske grupe; min-max + 'oko'; ≤√n literala; raw; po klasi; bez pretrage; linear, log veza | ekspertske grupe; min-max + 'oko'; ≤√n literala; raw; po klasi; ABC pretraga (3 semena); linear, log veza | standardna podešavanja |
| stocknet_up | ekspertske grupe; min-max; ≤2 literala; raw; ugrađeni vektori: prototype; ABC pretraga (3 semena); linear | – | standardna podešavanja |
| stocknet_size | ekspertske grupe; min-max; ≤2 literala; raw; ugrađeni vektori: prototype; ABC pretraga (3 semena); linear | – | standardna podešavanja |
| emotions | ekspertske grupe; min-max; ≤√n literala; raw; bez pretrage; linear | ekspertske grupe; min-max; ≤√n literala; raw; ABC pretraga (3 semena); linear | standardna podešavanja |
| yeast | grupe: varclus; min-max; ≤√n literala; raw; bez pretrage; linear | grupe: varclus; min-max; ≤√n literala; raw; ABC pretraga (3 semena); linear | standardna podešavanja |
<!-- setups:end -->

U poslednjoj koloni svaki model za poređenje je naveden sa receptom transformacija i podešavanjima na koja je
podešen; EBM svuda radi sa svoja dva fiksna podešavanja (§2).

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
Svaki broj u ovom odeljku potiče od podataka koji nisu učestvovali ni u jednom izboru (§1.6): od zadržanog dela svakog
zadatka, korišćenog jednom po postavci. Tabele iz fajlova sa rezultatima piše
[`scripts/results_glance.py`](scripts/results_glance.py), pa ne mogu da se razilaze sa izveštajima u
[`docs/results/`](docs/results).

**Kako je poređenje održano poštenim.** Svi modeli vide iste redove, iste podele i iste promenljive (kolone izabranih
grupa sa njihovim transformacijama; ugrađeni vektori kao sirove dimenzije). Na prvih devet zadataka IBA postavke su
izabrane iz velike razvojne mreže (E9, E10, E16), pa su i modeli za poređenje podešeni na istim razvojnim podelama
(E19: recept transformacija × glavni hiperparametri, 702 pokretanja), i u tabelama ispod je podešena verzija. IBA mreža
je ipak bila veća (oko 270 do 1.100 razvojnih pokretanja po zadatku, prema 1 do 24 podešavanja po modelu za poređenje;
ridž i laso regresija same biraju kaznu unutrašnjom unakrsnom validacijom), logistička regresija nad formulama
zadržava podrazumevanu kaznu dok je kazna sirovog linearnog modela podešena, a EBM radi sa dva fiksna podešavanja
(podrazumevanim u biblioteci interpret i lakšim), jer jedno učenje sa podrazumevanim podešavanjima traje do 1,5 sata.
Na drugim skupovima podataka i zadacima sa više oznaka ništa nije podešavano: jedan IBA recept utvrđen unapred protiv
modela za poređenje sa standardnim podešavanjima.

### 5.1 Rezultati na zadržanom delu po zadatku

**IBA podrazumevani** je nepodešen model (§3.2), **IBA čitljivi** jedna formula po grupi pod linearnim modelom kako je
izabrano u razvoju, **IBA najbolji** najbolja razvojna postavka bilo koje vrste, a **čitljivi, 3 prozora** čitljivi
model na tri prozora zadržanog dela (E13, srednja vrednost ± standardna devijacija; §5.5). **Najbolji drugi
interpretabilni ¹** je najbolji od lasa, stabla odlučivanja, RuleFit-a, simboličke regresije i dva EBM podešavanja;
**sirovi linearni** linearni model na istim promenljivama; **sirovi pojačani ¹** bolji od LightGBM-a i XGBoost-a.
Najbolja vrednost u svakom redu je podebljana.

<!-- glance:start -->
| zadatak | metrika | IBA podrazumevani | IBA čitljivi | IBA najbolji | čitljivi, 3 prozora | najbolji drugi interpretabilni ¹ | sirovi linearni | sirovi pojačani ¹ |
|---|---|---|---|---|---|---|---|---|
| crop | log gubitak ↓ | 0,229 | 0,128 | 0,128 | 0,128 ± 0,041 | **0,121** (EBM pun) | 0,168 | 0,148 (LightGBM) |
| dsads | log gubitak ↓ | 0,493 | 0,512 | 0,512 | 0,512 ± 0,368 | 0,293 (EBM pun) | **0,263** | 0,446 (LightGBM) |
| ett_change | RMSE ↓ | 1,471 | 1,466 | 1,531 | 1,456 ± 0,145 | **1,403** (RuleFit) | 1,671 | 1,562 (XGBoost) |
| ett_rise | log gubitak ↓ | 0,359 | 0,376 | 0,365 | 0,374 ± 0,003 | **0,338** (SR) | 0,395 | 0,365 (XGBoost) |
| jena_change | RMSE ↓ | 2,635 | 2,404 | 1,753 | 2,396 ± 0,118 | 1,832 (EBM pun) | 2,199 | **1,610** (XGBoost) |
| jena_frost | log gubitak ↓ | 0,204 | 0,203 | 0,201 | 0,204 ± 0,130 | 0,196 (laso) | 0,195 | **0,185** (XGBoost) |
| occupancy | log gubitak ↓ | 0,134 | 0,05942 | 0,104 | 0,07822 ± 0,02267 | **0,05335** (SR) | 0,07697 | 0,102 (LightGBM) |
| skab | PR-AUC ↑ | 0,361 | 0,364 | 0,398 | 0,337 ± 0,145 | **0,635** (RuleFit) | 0,360 | 0,418 (LightGBM) |
| skippd | RMSE ↓ | 3,919 | 3,629 | 3,629 | 3,213 ± 1,836 | **3,560** (laso) | 3,657 | 3,560 (LightGBM) |
| appliances_change ² | RMSE ↓ | 0,366 | 0,357 | 0,350 | 0,350 ± 0,053 | **0,318** (RuleFit) | 0,334 | 0,376 (LightGBM) |
| appliances_spike ² | log gubitak ↓ | 0,392 | 0,383 | 0,386 | 0,390 ± 0,053 | 0,362 (stablo) | 0,384 | **0,360** (XGBoost) |
| beijing_change ² | RMSE ↓ | 2,690 | 2,688 | 2,676 | 2,674 ± 0,120 | 2,261 (EBM pun) | 2,443 | **2,026** (LightGBM) |
| beijing_frost ² | log gubitak ↓ | 0,128 | 0,125 | 0,122 | 0,186 ± 0,045 | 0,120 (laso) | **0,120** | 0,130 (XGBoost) |
| drybean ² | log gubitak ↓ | 0,197 | 0,189 | 0,186 | 0,189 ± 0,001 | 0,166 (EBM pun) | 0,195 | **0,164** (XGBoost) |
| ett2_change ² | RMSE ↓ | 4,094 | 4,023 | 3,949 | 4,000 ± 0,436 | 3,451 (stablo) | 4,011 | **2,973** (XGBoost) |
| ett2_rise ² | log gubitak ↓ | 0,243 | 0,230 | 0,235 | 0,229 ± 0,011 | 0,207 (SR) | 0,217 | **0,190** (XGBoost) |
| smd ² | PR-AUC ↑ | 0,001355 | **0,09162** | 0,0572 | 0,183 ± 0,236 | 0,01108 (stablo) | 0,007099 | 0,007901 (LightGBM) |
| stocknet_size ³ | RMSE ↓ | 0,01108 | 0,01094 | 0,01094 |  | 0,01091 (RuleFit) | 0,01095 | **0,01087** (XGBoost) |
| stocknet_up ³ | log gubitak ↓ | 0,691 | 0,694 | 0,694 |  | **0,680** (stablo) | 0,690 | 0,765 (LightGBM) |
| emotions ⁴ | log gubitak ↓ | 0,412 | 0,425 | 0,418 |  | **0,372** (EBM) | 0,441 | 0,375 (XGBoost) |
| yeast ⁴ | log gubitak ↓ | 0,480 | 0,450 | 0,453 |  | **0,423** (EBM) | 0,459 | 0,424 (XGBoost) |
<!-- glance:end -->

¹ Najbolji od više modela, izabran na samom zadržanom delu, pa su ove kolone ulepšane; svaka IBA kolona je
izabrana pre korišćenja zadržanog dela. EBM pun = podrazumevana podešavanja biblioteke interpret, EBM = lakše
podešavanje, SR = simbolička regresija. ² Drugi skupovi podataka: IBA recept je utvrđen pre nego što su podaci
viđeni (E15). ³ StockNet: postavke izabrane u njegovom sopstvenom razvoju (E11). ⁴ Više oznaka: srednji log gubitak
po oznakama (E18).

![Rezultati na zadržanom delu: svaki model prema najboljem modelu na sirovim promenljivama](docs/figures/confirmation.png)

### 5.2 Čitljivi IBA protiv svakog modela

Za svaki drugi model: na koliko zadataka je čitljivi IBA model bolji ili lošiji na zadržanom delu, i medijana
relativne razlike (+ = IBA bolji). Ista tabela protiv nepodešenih modela za poređenje je u
[HEAD_TO_HEAD.md](docs/results/HEAD_TO_HEAD.md).

<!-- h2h:start -->
| čitljivi IBA protiv | zadataka | IBA bolji | IBA lošiji | medijana razlike (+ = IBA bolji) |
|---|---|---|---|---|
| IBA podrazumevani | 21 | 17 | 4 | +2,1 % |
| sirovi linearni | 21 | 12 | 9 | +0,2 % |
| laso | 21 | 6 | 15 | -3,1 % |
| stablo odlučivanja | 21 | 11 | 10 | +1,4 % |
| RuleFit | 18 | 10 | 8 | +7,0 % |
| simbolička regresija | 18 | 11 | 7 | +1,0 % |
| EBM (lakša podešavanja) | 21 | 11 | 10 | +7,8 % |
| EBM (podrazumevano u interpret) | 21 | 13 | 8 | +11,3 % |
| sirovi LightGBM | 21 | 7 | 14 | -1,9 % |
| sirovi XGBoost | 21 | 9 | 12 | -3,1 % |
| linearni na ulazima 'oko' | 3 | 1 | 2 | 0,0 % |
<!-- h2h:end -->

### 5.3 Šta čitljivi modeli kažu

Čitljivi model je nekoliko ponderisanih iskaza, po jedan za svaku grupu. Dva primera, naučena na svim razvojnim redovima
i potvrđena na zadržanom delu; svaka težina se odnosi na standardizovanu vrednost iskaza, pa su težine uporedive unutar
modela. Formule svih zadataka navedene su u [izveštaju
E12](docs/results/E12_confirmation_confirmation.md#formulas-of-tuned_readable-final-split).

**Occupancy** (da li je kancelarija zauzeta; log gubitak 0,059 na zadržanom delu):

| grupa | iskaz | težina |
|---|---|---|
| svetlo | svetlo je visoko | +3,25 |
| vazduh | CO₂ je visok | +1,33 |
| kalendar | radni je dan I kosinus sata NIJE visok (nije noć) | +0,80 |
| toplota | temperatura je visoka | −0,94 |

Prva tri iskaza se čitaju očekivano. Negativna težina temperature, kada su svetlo i CO₂ poznati, je vrsta nalaza koju
čitalac može da proveri na samoj zgradi umesto da je prihvati na poverenje.

**SKIPP'D** (solarna snaga 15 minuta unapred iz kamere neba, vremenske prognoze i nedavne snage; RMSE 3,63 na zadržanom
delu, srednja vrednost tri semena pretrage; iskazi su iz semena 0):

| grupa | iskaz | težina |
|---|---|---|
| vedro nebo | snaga pri vedrom nebu u ciljnom trenutku je visoka | +4,50 |
| istorija snage | snaga sada je visoka I indeks vedrog neba sada je visok | +1,97 |
| slika neba | nebo liči na prototip 2 I NE liči na prototip 3 | −1,63 |
| sunce | sinus azimuta sunca je visok | +0,29 |
| vremenska prognoza | prognozirana oblačnost je visoka | −0,29 |

Slika neba ulazi kao iskaz o tome na koji od četiri naučena prototipa neba liči; aplikacija opisuje svaki prototip
redovima koji su mu najbliži. Na ovom zadatku pretraga je krenula od formule koju je jezički model predložio iz
opisa promenljivih (E10).

### 5.4 Interpretabilnost, izmerena

Čitljivost je izmerena, a ne pretpostavljena (E17, na razvojnim podelama): **veličina** je ono što čitalac mora da
pročita (literali u svim formulama; ulazi, listovi, pravila ili čvorovi programa kod drugih modela), **stabilnost** je
srednja Žakarova (Jaccard) sličnost objašnjenja, i ulaza koje ono koristi, između razvojnih podela (1 = svaki put
isto), a **vernost** je rang-korelacija između težine člana i porasta gubitka kada se član ukloni (modeli sa linearnim
modelom na vrhu). Svaki model za poređenje je meren sa podešavanjima sa kojima je potvrđen. Medijane po zadacima:

<!-- interp:start -->
| model | zadataka | medijana veličine | stabilnost objašnjenja | stabilnost ulaza | vernost |
|---|---|---|---|---|---|
| IBA čitljivi | 21 | 9 literala | 0,46 | 0,66 | 0,63 |
| laso | 21 | 14 ulaza | 0,69 | 0,69 | 0,50 |
| stablo odlučivanja | 21 | 15 listova | 0,50 | 0,50 |  |
| RuleFit | 18 | 30 pravila i članova | 0,56 | 0,56 |  |
| simbolička regresija | 18 | 25 čvorova | 0,50 | 0,50 |  |
<!-- interp:end -->

* **Kratak za jedan cilj.** Za jedan cilj čitljivi model se čita kao 1–20 literala (medijana 8), prema medijani od 13
  ulaza za laso, 15 listova za stablo odlučivanja, oko 30 pravila i članova za RuleFit i 25 čvorova za simboličku
  regresiju. Sa jednim skupom formula po klasi ili oznaci postaje dug: Dry Bean 31 literal, Emotions 120, crop 130,
  Yeast 606 i DSADS 725; svaki skup je kratak, ali skupova za čitanje je mnogo.
* **Veran.** Iskaz kojem model daje najveću težinu je i onaj čije uklanjanje najviše šteti u 74 % podela (laso:
  54 %), a rang-korelacija između težina i gubitaka pri uklanjanju ima medijanu 0,63 (laso 0,50).
* **Manje stabilan u literalima nego u promenljivama.** Iste promenljive koristi otprilike jednako dosledno kao drugi
  modeli (stabilnost ulaza 0,66, prema 0,50–0,69), ali ih od podele do podele (0,46) i od semena do semena pretrage
  (0,31) kombinuje u drugačije literale. Konsenzus formule, ili član za stabilnost u pretrazi, su sledeći korak. EBM
  nije u tabeli: on čuva po jednu funkciju oblika za svaki ulaz i njihove interakcije, krivu za čitanje po ulazu, a
  ne iskaz.

### 5.5 Robusnost

* **Tri zadržana prozora (E13).** Svaka potvrđena postavka je ponovo pokrenuta na tri prozora zadržanog dela (vremenske
  serije: uzastopni prozori, svaki učen na svemu pre njega; ostali podaci: tri dela zadržanog dela); kolona *čitljivi, 3
  prozora* u §5.1 daje srednju vrednost i standardnu devijaciju. Prozori se dosta razlikuju: standardna devijacija
  čitljivog modela preko prozora je medijanski 15 % njegove srednje vrednosti, pa razlike od nekoliko procenata između
  modela leže unutar promena od jednog perioda do drugog. U proseku preko prozora čitljivi model je bolji od
  podrazumevanog IBA modela na 14 od 17 zadataka sa prozorima, a od linearnog modela na 6 (9 na jednom zadržanom delu)
  ([izveštaj E13](docs/results/E13_rolling_summary.md)).
* **Semena i mašine (E14).** Deset semena pretrage formula, na zadržanom delu, na dve mašine: standardna devijacija
  preko semena je 1–2 % metrike (10 % na occupancy, čiji je log gubitak vrlo mali). Pošto pretraga zaokružuje
  vrednost prilagođenosti na devet značajnih cifara, Apple-silicon virtuelna mašina i x86 mašina u oblaku daju isti
  rezultat za svako seme na pet od šest postavki (na crop se razlikuju najviše za 0,0004). Ovo je mereno na postavkama
  ranijeg kruga izbora; crop, Jena change i occupancy sada imaju druge postavke.
* **Koliko koji izbor znači (E9, E16).** Slika pokazuje, po zadatku, koliko su postavke sa svakom opcijom u proseku
  udaljene od najbolje postavke zadatka (žaljenje, eng. regret). Granica literala gotovo da nije bitna (svaki red je
  skoro konstantan preko L2, L3 i √n), a skaliranje je malo bitno; najviše su bitni grupisanje i model na vrhu, i to
  različito po zadatku. U proseku su ekspertske grupe najbolje na DSADS, occupancy i SKIPP'D, neki metod klasterovanja
  na crop i oba ETT zadatka, a jedna promenljiva po grupi na Jeni i SKAB-u; linearni model na vrhu je u proseku najbolji
  na pet od devet zadataka.

![Srednje žaljenje po opciji dizajna i zadatku](docs/figures/tuning_regret.png)

### 5.6 Nalazi

1. **Otprilike tačan kao linearni model na svim promenljivama, a čitljiv.** Na 21 zadatku sa zadržanim delom čitljivi
   model je bolji od linearnog modela na istim promenljivama na 12, a lošiji na 9 (medijana razlike +0,2 %), i bolji
   od nepodešenog IBA modela na 17. Svaki njegov ulaz je iskaz koji čitalac može da proveri, a iskaz kojem daje najveću
   težinu obično je i onaj na koji se model najviše oslanja (§5.4).
2. **Protiv drugih interpretabilnih modela** bolji je od podešenog stabla odlučivanja na 11 od 21 zadatka, od RuleFit-a
   na 10 od 18, od simboličke regresije na 11 od 18 i od dva EBM podešavanja na 11 i 13 od 21, ali zaostaje za lasom na
   15 od 21 (medijana razlike −3,1 %): linearni model sa L1 izborom na sirovim promenljivama je jak i jednostavan
   model za poređenje.
3. **Pojačana stabla ostaju tačnija**, za medijanu od 2–3 % (podešeni LightGBM je bolji na 14 od 21 zadatka, XGBoost
   na 12), a za mnogo više tamo gde je signal u pragovima i interakcijama: anomalije u SKAB-u (PR-AUC 0,36 prema 0,64
   za RuleFit), promena temperature u Jeni (RMSE 2,40 prema 1,61), u Pekingu i u ETTh2. Na promeni temperature u Jeni
   najbolja razvojna postavka uopšte već je stavila pojačani model iznad formula (IBA najbolji, 1,75), što zatvara veći
   deo te razlike.
4. **Klase koje žive u pojasevima promenljive (crop).** Sa atributima "oko" i logaritamskom vezom čitljivi model
   dostiže log gubitak 0,128 i tačnost 96 % na crop, ispred podešenog linearnog modela (0,168) i LightGBM-a (0,149) i
   blizu EBM-a (0,121). Linearni model na istim atributima "oko" bez formula postiže isto (0,128): tačnost dolazi od
   atributa, a formule dodaju čitljivost.
5. **Preterana sigurnost na novim ljudima (DSADS).** Zadržani deo DSADS-a čine ljudi koji nisu viđeni u učenju.
   Čitljivi model tačno klasifikuje 88 % njihovih prozora (podešeni linearni model 92 %), ali mu je log gubitak 0,51
   prema 0,26: 4,5 % prozora nosi dve trećine gubitka. Pod logaritamskom vezom proizvod iskaza "oko" ponaša se kao
   naivni Bajesov skor, koji postaje vrlo siguran kada pokreti nove osobe padnu van opsega ljudi iz učenja. Razvojne
   podele, koje takođe izdvajaju ljude, to nisu pokazale (0,17), a postavka izabrana pre nego što su klasterovane grupe
   ušle u mrežu bila je bolja na zadržanom delu (0,32). Kalibracija logaritamske veze, ili njeno ograničavanje, je
   očigledan sledeći korak.
6. **Recept utvrđen unapred (drugi skupovi podataka).** Na osam zadataka pet drugih skupova podataka utvrđeni recept
   je bolji od podrazumevanog IBA modela na svih osam, ali od linearnog modela samo na tri (Appliances spike, Dry Bean,
   SMD): bez podešavanja čitljivi model je nešto manje tačan od linearnog. Njegova velika prednost na SMD-u (PR-AUC
   0,092 prema najviše 0,011) počiva na sedam anomalnih redova.
7. **Tekst i više oznaka.** Na StockNet-u smer sledećeg pomeranja akcije je blizu slučajnog za svaki model (tačnost
   47–55 %). Jedini izuzetak, stablo odlučivanja sa 60 %, deli samo po prinosu i volatilnosti tržišta prethodnog dana,
   koje svih 88 akcija dele u jednom danu, pa njegov zadržani deo ima samo 64 nezavisna dana. Veličina pomeranja se
   predviđa iz volatilnosti, a ne iz tvitova, i čitljivi model je u ravni sa ostalima. Na dva zadatka sa više oznaka
   bolji je od linearnog modela (Yeast 0,450 prema 0,459, Emotions 0,425 prema 0,441), a zaostaje za EBM-om i XGBoost-om
   (0,37–0,42).
8. **Podešavanje modela za poređenje** ih je poboljšalo na zadržanom delu tamo gde je standardno podešavanje bilo loše,
   a ponekad pogoršalo drugde (§5, poštenost;
   [HISTORY.md](docs/HISTORY.md#round-2-e9-e10-e16-tuning-the-set-up-per-task)). Prema njihovim nepodešenim verzijama
   ishod čitljivog modela menja se za najviše tri zadatka po modelu ([HEAD_TO_HEAD.md](docs/results/HEAD_TO_HEAD.md)).

### 5.7 Ograničenja

* **Jedan zadržani deo po zadatku.** Svaki broj potvrde potiče iz jednog zadržanog perioda ili uzorka. Tri klizna
  prozora (E13) i upareni testovi u izveštajima pokazuju koliko se on pomera; razlike od nekoliko procenata između
  modela često su unutar tog opsega.
* **Mali zadržani delovi.** SMD ima 7 anomalnih redova među 4.272 u zadržanom delu, a Emotions 89 test redova, pa su
  njihovi brojevi nepouzdani.
* **Kolone "najbolji od" ulepšavaju modele za poređenje** (fusnota ¹); tabela jedan na jedan (§5.2) poredi jedan model
  sa jednim modelom.
* **Budžeti podešavanja se razlikuju.** IBA postavke su imale veću razvojnu mrežu od modela za poređenje (§5,
  poštenost); EBM nije podešavan, a simbolička regresija je rađena samo sa gplearn-om (PySR zahteva Juliju, koja nije
  bila dostupna), učena na najviše 5.000 redova.
* **Početne formule jezičkog modela** izvučene su jednom po zadatku i sačuvane; njihova varijansa preko izvlačenja nije
  merena.
* **Duge formule po klasi.** Sa jednim skupom formula po klasi, zadatak sa 19 klasa ima 19 skupova iskaza; svaki je
  kratak, ali zajedno su dugi za čitanje.
* **Stabilnost literala.** Promenljive koje čitljivi model koristi vraćaju se preko podela pouzdanije od samih literala
  (§5.4); jednu formulu treba čitati kao jedan dobar opis, a ne kao jedini.
* **Podaci.** Zapis iz Jene ima dve praznine; u 12 od 70.035 redova (0,02 %) promena za 6 sati računata je preko
  praznine ([DESIGN.md](docs/DESIGN.md)). Ponovljivost preko semena i mašina (E14) merena je na postavkama ranijeg
  kruga izbora.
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
