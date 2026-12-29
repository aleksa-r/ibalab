# ibalab

[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

[English](README.md) · **Srpski**

**Interpretabilni modeli iz logičkih formula.** ibalab gradi modele predviđanja čiji su ulazi nekoliko logičkih iskaza
o grupama promenljivih, na primer *"tačka rošenja NIJE visoka I gustina vazduha je visoka"*. Svaki iskaz važi u nekom
stepenu između 0 i 1, koji se računa Radojevićevom **interpolativnom Bulovom algebrom (IBA)**, a linearni model
ponderiše iskaze: jedan iskaz po grupi, jedna težina po iskazu. Alat radi regresiju, binarnu i višeklasnu
klasifikaciju, klasifikaciju sa više oznaka i detekciju anomalija, na vremenskim serijama i običnim tabelama,
uključujući multimodalne podatke (slike, pokret, tekst) preko vektorskih reprezentacija (embeddings).

**Sve se podešava, u YAML fajlu ili u aplikaciji.** Svaki korak opisan ispod (transformacije, grupe, atributi, granica
broja literala, algoritam pretrage, model iznad formula) je opcija (§2), a Streamlit aplikacija svaku od njih
postavlja uz kratko objašnjenje, na srpskom ili engleskom, nad vašim CSV fajlom:
[demonstracija korak po korak](docs/DEMO.sr.md) ([English](docs/DEMO.md)). Kako se računa jedno predviđanje, broj po
broj, prikazano je u [docs/PREDICTION_WALKTHROUGH.sr.md](docs/PREDICTION_WALKTHROUGH.sr.md).

Ovaj dokument opisuje metod (§1), svaku opciju konfiguracije (§2), 22 zadatka na 16 javnih skupova podataka i kako je
svaki modelovan (§3), eksperimente (§4) i njihove konačne rezultate (§5). Kako je metod razvijan, eksperiment po
eksperiment, zapisano je posebno u [docs/HISTORY.md](docs/HISTORY.md) (na engleskom).

**Ukratko.**

* **Metod.** Svaka grupa promenljivih dobija jedan kratak logički iskaz, konjunkciju nekoliko literala kao što su
  *"x je visoko"*, *"x NIJE visoko"* ili *"x je oko v"*, čiji je stepen istinitosti u [0, 1] njegov generalizovani Bulov
  polinom; linearni model ponderiše iskaze (§1). Predviđanje se objašnjava sa nekoliko iskaza i njihovim težinama.
* **Tačnost na 22 test skupa** (§5). Čitljivi model je otprilike tačan kao linearni model nad svim promenljivama
  (bolji na 12 zadataka, lošiji na 10, medijana razlike +0,1 %) i bolji od nepodešenog IBA modela na 18, sa modelom
  iznad iskaza podešenim kao i modeli za poređenje (E23). U ravni je sa podešenim stablom odlučivanja (11 od 22), a
  ispred RuleFit-a, simboličke regresije i EBM-a na polovini zadataka ili više; laso i boosting modeli (LightGBM,
  XGBoost) tačniji su za medijanu od 1–5 %, a za mnogo više tamo gde je signal u pragovima i interakcijama.
* **Čitljivost, izmerena** (§5.4). Za jedan cilj čitljivi model ima medijanu od 9 literala, manje nego što drugi
  interpretabilni modeli imaju ulaza, listova, pravila ili čvorova (15–30), a iskaz sa najvećom težinom je u 74 %
  podela i onaj na koji se model najviše oslanja. Sa posebnim skupom formula za svaku klasu postaje dug (130 literala
  na crop).
* **Slabe tačke** (§5.6, §5.7). Sa atributima "oko" i logaritamskom vezom previše je siguran na ljudima koje nije
  video (DSADS; jača kazna izabrana u razvoju smanjuje mu log-gubitak sa 0,51 na 0,38, što je i dalje iza 0,26
  linearnog modela); recept zadat unapred zaostaje za linearnim modelom na novim skupovima podataka; na PSM-u, većem
  testu anomalija, njegovi iskazi nisu preneli ono što su naučili na ranijim anomalijama na kasnije; a formule mu se
  menjaju od podele do podele više nego promenljive koje koristi (formule konsenzusa pomažu samo tamo gde je to izazvala
  pretraga, E25). Šira pretraga (roj čestica, diferencijalna evolucija, dva iskaza po grupi; E20) pomogla je samo tamo
  gde je pretraga već pomagala. Za više oznaka jedan zajednički skup formula (E26) je 7–15 puta kraći, uz otprilike
  istu tačnost.
* **Iskazi se prenose, težine ne** (Studija 2, [§5.8](#58-studija-2-da-li-se-iskazi-prenose)). Na 52 uparena prenosa
  (druge SMD mašine, druge pekinške stanice, ETTh2 i ETTm2, drugi SKAB eksperimenti) iskazi izvora sa ponovo
  naučenim težinama su u granici od 10 % od sopstvenog recepta cilja na 42 i tuku podrazumevani IBA model na 38; sa
  zamrznutim težinama na 27.

**Sadržaj:** [1 Metod](#1-metod) · [2 Konfiguracija](#2-konfiguracija) · [3 Podaci i zadaci](#3-podaci-i-zadaci) ·
[4 Eksperimenti](#4-eksperimenti) · [5 Rezultati](#5-rezultati) · [6 Korišćenje](#6-korišćenje) ·
[7 Repozitorijum](#7-repozitorijum) · [8 Literatura](#8-literatura)

## 1. Metod

![Tok metoda: podaci, transformacije, grupe, atributi, jedan iskaz po grupi, pretraga, stepeni istinitosti, model](docs/figures/pipeline_sr.png)

### 1.1 Interpolativna Bulova algebra

IBA je realnovrednosna realizacija konačne Bulove algebre koja čuva sve Bulove zakone (Radojević, 2000, 2008). U
Radojevićevoj notaciji:

* **Primarni atributi** Ω = {a₁, …, aₙ} generišu Bulovu algebru BA(Ω). Svaki atribut ima vrednost aᵢ(x) ∈ [0, 1] za
  objekat x (ovde: red podataka).
* Svaki element φ ∈ BA(Ω), **logička funkcija** atributa, je disjunkcija **atoma**. Atom α(S), po jedan za svaki
  podskup S ⊆ Ω, kaže da važe tačno atributi iz S: to je konjunkcija svih aᵢ iz S i svih ¬aⱼ van S. Koje atome φ
  sadrži određuje njena **struktura** σᵩ(S) ∈ {0, 1}. Struktura ne zavisi od vrednosti, i zato svaki Bulov zakon
  (isključenje trećeg, neprotivrečnost, De Morganovi zakoni…) važi za bilo koje vrednosti u [0, 1].
* Vrednost funkcije φ je njen **generalizovani Bulov polinom** (GBP), φ⊗, koji se računa **generalizovanim
  proizvodom** ⊗: t-normom pod kojom svaki atom ostaje nenegativan. Običan proizvod a ⊗ b = ab odgovara atributima
  koji se tretiraju kao nezavisni; a ⊗ b = min(a, b) odgovara atributima koji mere istu veličinu.

![GBP logičke funkcije: zbir vrednosti njenih atoma](docs/figures/eq/gbp.png)

* Iz toga slede pravila ispod; na primer (a ∧ ¬b)⊗ = a − a ⊗ b, što je pod običnim proizvodom a(1 − b).

![Pravila za konjunkciju, negaciju i disjunkciju](docs/figures/eq/rules.png)

* **Logička agregacija** spaja više logičkih funkcija u jednu vrednost:

![Logička agregacija: konveksna kombinacija GBP-ova](docs/figures/eq/la.png)

### 1.2 Od podataka do primarnih atributa

Svaka promenljiva x (izvorna ili transformisana, §1.6) postaje primarni atribut a = *"x je visoko"*, broj u
[0,01, 0,99] koji se uči samo na redovima za učenje. Postoje dva načina skaliranja:

![Min-max i rang skaliranje](docs/figures/eq/scaling_sr.png)

* **min-max** je linearno između minimuma i maksimuma na učenju, kao u izvornom IBA metodu; jedna ekstremna vrednost
  sabija sve ostale.
* **rang** je udeo vrednosti za učenje manjih od x (jednake se računaju upola): empirijska funkcija raspodele. I on je
  između 0,01 i 0,99, ali ravnomerno raspoređen, pa *"x je visoko"* znači *"x je u gornjem delu svog uobičajenog
  opsega"* (0,9 = veće od 90 % redova za učenje), a ekstremna vrednost jednostavno dobija najviši rang. Nova vrednost
  veća od svih vrednosti za učenje dobija 0,99.

**"x je oko v"** opisuje klasu koja živi u pojasu promenljive (*"pH je oko 6,5"*), što *"x je visoko"* ne može. Za
klasu c atribut je zvono oko tipične vrednosti klase: v je medijana promenljive x na redovima za učenje klase c
(medijana, jer je otporna na ekstremne vrednosti klase), a širina s je robusno rasipanje klase. Vrednost je 1 u tački
v i pada na oko 0,6 na udaljenosti od jedne širine:

![Atribut 'oko'](docs/figures/eq/about_sr.png)

Kod više klasa svaka klasa dobija svoje atribute "oko"; kod binarnog zadatka ili anomalija mogu se računati oko klase
događaja, ali E20 je pokazao da to ne pomaže: događaj kao što je mraz leži na jednom kraju promenljive, a to već
opisuje *"x je visoko"*. Kao i svaki atribut, ostaje u [0,01, 0,99], pa se algebra iznad ne menja.

**Vektorska reprezentacija** (embedding) je naučeni vektor po redu (slika neba, prozor pokreta tela, tvitovi jednog
dana) čije pojedinačne dimenzije čitaocu ništa ne znače. Pre nego što uđe u formulu, sažima se u nekoliko atributa sa
značenjem:

* **prototipovi** (podrazumevano): k-means na reprezentacijama za učenje pronalazi k tipičnih slučajeva, *prototipova*,
  a atribut *"liči na prototip j"* je kosinusna sličnost sa j-tim. "Prototip" nije pojam vezan za skup podataka: to je
  tipičan primer koji čitalac može da pogleda, preko redova koji su mu najbliži. Na SKIPP'D-u prototip je tipično nebo
  (vedro, delimično oblačno, oblačno); na StockNet-u tipičan dan tvitova o jednoj akciji; u finansijama uopšte to može
  biti tipična vest (zarada bolja od očekivane, smanjenje preporuke) ili tipičan oblik knjige naloga.
* **pomoćni model** (probe): predviđanje malog modela naučenog na reprezentaciji, van podele na kojoj se uči
  (*"tekst predviđa rast"*);
* **glavne komponente** reprezentacije.

### 1.3 Jedna logička funkcija po grupi

Promenljive su raspoređene u **grupe** G₁, …, Gₘ (temperatura, vlažnost, električno stanje motora…), svaka sa svojim
atributima Ωₖ. Grupe dolaze uz svaki skup podataka (ekspertske grupe) ili se dobijaju klasterovanjem Spirmanovih
korelacija na redovima za učenje (hijerarhijsko, spektralno, k-means ili VARCLUS; grupe veće od zadate granice ponovo
se dele). Za svaku grupu metod bira jednu logičku funkciju φₖ ∈ BA(Ωₖ) čitljivog oblika: **konjunkciju najviše L
literala** nad različitim atributima, gde je literal atribut a ili njegova negacija ¬a. Sa potvrđenim atributima Aₖ i
negiranim atributima Nₖ njen GBP je

![GBP konjunkcije literala](docs/figures/eq/conj_sr.png)

Na primer *"deficit pritiska vodene pare je visok I brzina vetra NIJE visoka"* ima vrednost a(1 − b): 0,9 × 0,8 = 0,72
kada je vazduh suv i nema vetra, a 0,9 × 0,1 = 0,09 kada je suv, ali duva vetar. Vrednost je stepen istinitosti, a ne
verovatnoća, i proizvod se smanjuje sa svakim literalom (dva literala sa 0,5 daju 0,25), pa se vrednost čita u odnosu
na uobičajeni nivo tog iskaza; model iznad formula je koristi standardizovanu na redovima za učenje (§1.5). Grupa može
biti i isključena. Granica L je fiksan broj ili raste sa brojem promenljivih u grupi n (⌈√n⌉ ili 1 + ⌊log₂ n⌋).
Konjunkcije drže iskaze kratkim; pod proizvodom duga konjunkcija ima vrednosti blizu 2⁻ᴸ i nosi malo signala, pa L
ostaje malo. Grupa po izboru može imati i **dva iskaza**, svaki konjunkciju sa sopstvenom težinom
(`iba.statements: 2`); u E20 je to pomoglo samo tamo gde je pretraga već pomagala, i čitljive konfiguracije za Jena
change, Jena frost i SKIPP'D ga koriste.

### 1.4 Pronalaženje formula

* **Početna formula iz korelacija na učenju**: za svaku grupu literal najjače povezan sa ciljem (Spirmanova
  korelacija; korelacioni odnos za klase), zatim dodatni literali dok veza konjunkcije sa ciljem raste bar za 2 %.
* **Pretraga** poboljšava iskaze svih grupa odjednom. Skup iskaza se ocenjuje gubitkom linearnog modela na
  **unutrašnjim podelama redova za učenje**, pomnoženim sa (1 + λ · broj literala), λ = 0,002; budžet broji različite
  ocenjene skupove iskaza (podrazumevano 400). Na raspolaganju su tri algoritma:
    * **veštačka kolonija pčela** (ABC; Karaboga, 2005) menja iskaze neposredno: zaposlene pčele probaju po jedan potez
      na skupu (dodavanje, uklanjanje, negacija ili zamena literala, uključivanje ili isključivanje grupe), pčele
      posmatrači se usmeravaju na bolje skupove, a izviđači ponovo pokreću skupove koji su prestali da se poboljšavaju;
    * **optimizacija rojem čestica** (PSO; Kennedy i Eberhart, 1995) i **diferencijalna evolucija** (DE/rand/1/bin;
      Storn i Price, 1997) rade nad kodom skupa iskaza: po jedan broj u [−1, 1] za svaki atribut; atribut čiji je broj
      po apsolutnoj vrednosti bar 0,5 ulazi u konjunkciju svoje grupe, potvrđen ako je broj pozitivan i negiran ako je
      negativan, redom od najvećeg do granice broja literala.
  Slučajna pretraga sa istim budžetom je kontrola.
* Drugi počeci: slučajna formula, prazna (pretraga gradi formule), ručno zadata, ili formule koje je jezički model
  predložio samo iz opisa promenljivih (nikad iz podataka), sačuvane jednom u [`priors/`](priors).
* **Više klasa**: svaka klasa dobija svoj skup formula (ta klasa protiv ostalih). **Više oznaka**: svaka oznaka je
  binarni model sa svojim skupom formula, na istim podelama.

### 1.5 Model iznad formula: logička agregacija

Čitljivi model je linearni model nad vrednostima GBP-ova (ridž regresija za brojeve, logistička regresija za klase,
po jedna ocena za svaku klasu kod više klasa):

![Model iznad formula: ponderisani zbir stepena istinitosti iskaza](docs/figures/eq/model.png)

To je uopštena logička agregacija: težine su slobodne i imaju znak umesto da budu konveksne, pa iskaz može da podigne
ili spusti predviđanje, a težina čiji znak protivreči značenju iskaza je vidljiva. **Doprinos** iskaza jednom
predviđanju je wₖ puta njegova standardizovana vrednost. Sa **logaritamskom vezom** model vidi log φₖ⊗: proizvod
literala postaje zbir logaritama stepena, koji linearni model ponderiše kao naivni Bajesov klasifikator. LightGBM ili
XGBoost mogu zameniti linearni model; na nekim zadacima predviđaju nešto bolje, ali se ne mogu čitati kao jedna težina
po iskazu.

**Jedno predviđanje, korak po korak.** [docs/PREDICTION_WALKTHROUGH.sr.md](docs/PREDICTION_WALKTHROUGH.sr.md) prati
jedan red zadatka occupancy sa stvarnim brojevima: sirovi ulazi → primarni atributi → iskazi → standardizovane
vrednosti → ponderisani zbir → verovatnoća, i od verovatnoća svih redova test skupa do log-gubitka prijavljenog u §5.

### 1.6 Transformacije i evaluacija bez curenja informacija

* **Transformacije** se računaju kauzalno (red t koristi samo redove do t) i nikad preko granice bloka (eksperimenta,
  dana, akcije): promena u odnosu na pre `lag` redova, z-skor u odnosu na poslednjih `window` redova, vrednost sa
  kašnjenjem, klizni prosek ili klizna standardna devijacija, log(1 + x). Izvedena promenljiva ostaje u grupi svoje
  promenljive. Skup transformacija može biti fiksan ili se bira po grupi na unutrašnjim podelama.
* **Test skup.** Završni deo svakog skupa podataka čuva se po strani: poslednjih 15 % vremenske serije, poslednji
  blokovi kod blokovskih podataka, stratifikovanih 15 % tabele, ili test skup koji dolazi uz podatke. Koristi se jednom
  po konfiguraciji (**potvrda**).
* **Razvojne podele** ostatka odlučuju o svemu ostalom: rastući prozor kroz vreme (walk-forward) za vremenske serije,
  sa razmakom od onoliko redova koliko oznaka gleda unapred (purge), celi blokovi za blokovske podatke,
  stratifikovane podele za tabele. **Unutrašnje podele** prate ista pravila unutar redova za učenje i služe samo
  pretrazi i izboru transformacija. **Uzastopni prozori** dele test skup na tri prozora, od kojih se svaki uči na svemu
  pre njega.
* **Upareni testovi** porede dve konfiguracije na istim test redovima: intervali poverenja bootstrap-om pomičnih
  blokova, Diebold–Marianov test sa HAC varijansom i Nadeau–Bengiov korigovani t-test preko razvojnih podela.

## 2. Konfiguracija

Jedan YAML fajl opisuje celu studiju; svaka opcija ima podrazumevanu vrednost, pa minimalnoj studiji trebaju samo
`data` i `task`. Aplikacija piše isti fajl.

```yaml
name: jena-frost
data: {source: jena}
task: {kind: binary}                              # mraz u narednih 24 h
transforms: {default: [raw, diff], select: auto}  # transformacije se biraju po grupi
groups: {mode: auto, method: hierarchical}        # grupe iz klasterovanja
iba: {scaler: minmax, max_literals: 2, init: correlation, search: abc, budget: 400}
estimator: {name: linear}
evaluation: {stage: development, n_splits: 4}
```

| opcija | vrednosti (prva je podrazumevana) | značenje |
|---|---|---|
| `data.source` | `occupancy`, `jena`, `ett`, `ett2`, `beijing`, `skab`, `smd`, `psm`, `appliances`, `crop`, `drybean`, `skippd`, `dsads`, `stocknet`, `emotions`, `yeast`, `cmapss`, `csv` | priloženi skup podataka ili vaš CSV (`params: {path, target, kind, time_column, block_column, …}`) |
| `data.max_rows` | nema / broj | zadržava poslednje redove (vremenska serija) ili stratifikovani uzorak |
| `task.kind` | `regression`, `binary`, `multiclass`, `anomaly`, `multilabel` | šta se predviđa; metrika RMSE, log-gubitak, log-gubitak, PR-AUC, prosečan log-gubitak po oznakama |
| `task.target` | podrazumevani cilj skupa | ciljna kolona |
| `task.horizon` | 0 | cilj se predviđa toliko redova unapred (vremenska serija) |
| `task.target_transform` | `level`, `change` | predviđa se vrednost ili njena promena u odnosu na sada |
| `task.threshold_quantile` | nema / 0–1 | binarni zadatak iz numeričkog cilja: 1 iznad ovog kvantila na učenju |
| `task.labels` | oznake skupa | 0/1 kolone zadatka sa više oznaka |
| `transforms.default` | `[raw]`; bilo šta od `raw`, `diff`, `zscore`, `lag`, `rolling_mean`, `rolling_std`, `log` | izvedene promenljive za svaku kolonu |
| `transforms.windows`, `lags` | `[24]`, `[1]` | prozor z-skora i kliznih statistika; kašnjenje za `lag` i `diff` |
| `transforms.per_group` | `{}` | transformacije za imenovane grupe |
| `transforms.select` | nema, `auto` | svaka grupa bira transformacije iz `candidates` na unutrašnjim podelama |
| `groups.mode` | `source`, `manual`, `auto`, `single`, `none` | ekspertske grupe, vaše grupe, klasterovanje, jedna grupa, jedna promenljiva po grupi |
| `groups.method` | `hierarchical`, `spectral`, `kmeans`, `varclus` | klasterovanje korelacija na učenju |
| `groups.k`, `k_range` | `auto`, `[2, 12]` | broj grupa, ili opseg u kome se procenjuje (silueta / razmak sopstvenih vrednosti / Kajzerovo pravilo) |
| `groups.max_group_size` | 8 | veći klasteri se ponovo dele |
| `groups.include`, `exclude` | sve | grupe (i reprezentacije `emb:<ime>`) koje se koriste ili izostavljaju |
| `embeddings.mode` | `prototype`, `probe`, `pca`, `raw`, `exclude` | kako vektorska reprezentacija postaje atributi |
| `embeddings.n_components` | 4 | broj prototipova / komponenti |
| `iba.scaler` | `rank`, `minmax` | kako se meri "x je visoko" |
| `iba.tnorm` | `product`, `minimum`; `copula`, `gumbel` | generalizovani proizvod ⊗; `copula` i `gumbel` se uče na redovima za učenje, pa se iskaz čita kao udeo tih redova (E28) |
| `iba.max_literals` | 2; broj, `sqrt`, `log2` | granica broja literala L po iskazu |
| `iba.init` | `correlation`, `random`, `empty`, `manual`, `llm` | početna formula (`manual_formula`, `llm_formula_file`) |
| `iba.search` | `none`, `abc`, `pso`, `de`, `random` | pretraga formula: kolonija pčela, roj čestica, diferencijalna evolucija, slučajna |
| `iba.budget`, `colony`, `literal_penalty` | 400, 16, 0,002 | broj različitih ocenjenih skupova iskaza, veličina kolonije (roja, populacije), λ |
| `iba.statements` | 1; 2, 3 | broj iskaza po grupi (šire područje pretrage) |
| `iba.per_class` | false | poseban skup formula za svaku klasu (više klasa) |
| `iba.about` | false | dodaje atribute "x je oko v" (po klasi; kod binarnih zadataka i anomalija oko klase događaja) |
| `iba.link` | `identity`, `log` | u model ulaze vrednosti formula ili njihovi logaritmi |
| `iba.link_floor` | 1e-6 | donja granica log veze: jedan iskaz dodaje najviše log(granica) (0.01 ga ograničava na −4,6) |
| `iba.consensus`, `consensus_share` | 0, 0.5 | formula konsenzusa: bira se na ovoliko delova redova za učenje (svaki izostavlja jedan deo) i zadržava literale izabrane na bar ovom udelu delova (E25) |
| `iba.shared_labels` | false | više oznaka: jedan skup formula zajednički za sve oznake, svaka oznaka sa sopstvenim težinama (E26) |
| `iba.add_statements`, `cross_groups`, `add_min_gain` | 0, 0, 0.005 | izabrana formula se dopunjuje sa najviše ovoliko iskaza, svaki je kandidat koji najbolje objašnjava ono što formula ne objašnjava, i ostaje samo ako popravi rezultat na unutrašnjim podelama bar za ovaj udeo; sa `cross_groups` = k iskaz može da spoji literale dve grupe (k najjačih iz svake) (E27) |
| `iba.thresholds` | `off`; `add`, `replace` | "x je iznad t", blagi prag na najboljoj tački preseka svake promenljive na redovima za učenje, pored "x je visoko" ili umesto njega (E29) |
| `iba.about_shape` | `gaussian`; `cauchy` | oblik atributa "x je oko v" (E29) |
| `iba.cuts`, `cut_rounding` | 1, `digits`; `spread` | koliko tačaka preseka "x je iznad t" promenljiva može da dobije; presek zaokružen na tri značajne cifre, ili na oko 1 % raspona promenljive |
| `iba.about_levels` | 0; 2–5 | regresija: "x je oko v" za tipičnu vrednost na svakom od ovoliko nivoa cilja |
| `iba.selection`, `max_statements`, `sparse_choice` | `search`, 0, `1se`; `sparse` | `sparse`: iskazi se biraju sa lasso putanje preko mnogo kandidata umesto jedne formule po grupi (E27) |
| `iba.seed` | 0 | seme (seed) početka, pretrage i klasterovanja |
| `iba.representation` | `iba`; `raw`, `lasso`, `pca`, `group_pca`, `raw_about` | IBA formule ili reprezentacija za poređenje (ispod) |
| `estimator.name` | `linear`; `lightgbm`, `xgboost`, `isolation_forest`, `ebm`, `ebm_full`, `tree`, `rulefit`, `symreg` | model iznad formula; `params` prenosi njegova podešavanja |
| `estimator.params` | `{}` | podešavanja modela, npr. `C` (logistička regresija), `lasso_C` (kazna za `representation: lasso` kod klasa), `max_depth`, `min_samples_leaf` (stablo), `num_leaves`, `max_depth`, `learning_rate`, `n_estimators` (LightGBM, XGBoost), `max_rules` (RuleFit), `parsimony_coefficient` (SR) |
| `estimator.calibration` | `none`, `temperature` | klase: jedna temperatura, procenjena na predviđanjima van podele unutar redova za učenje, preskalira verovatnoće (E24) |
| `estimator.family` | `auto`; `poisson`, `ordinal`, `cox` | linearni model iznad formula za brojčani cilj: grebena regresija; brojanja; uređene ocene; vreme do događaja (`params: {C, horizon}`: vremena od `horizon` naviše su tu cenzurisana). Svaki model predviđa očekivanu vrednost, pa se porede istim RMSE |
| `evaluation.stage` | `development`, `confirmation`, `rolling` | podele razvojnog dela, test skup, ili test skup u `windows` prozora |
| `evaluation.n_splits`, `repeats`, `inner_splits` | 4, 1, 3 | razvojne podele, ponavljanja stratifikovanih podela, unutrašnje podele |
| `evaluation.test_fraction`, `seed` | 0,15, 0 | udeo test skupa (osim ako izvor ima svoj test skup); seme podela |
| `evaluation.extra_metrics` | `[]`; `poisson_deviance`, `weighted_kappa`, `concordance` | regresija: prikazuju se uz RMSE |

**Modeli za poređenje** prolaze kroz isti tok, na istim podelama i istim promenljivama (kolone izabranih grupa sa
njihovim transformacijama, a reprezentacije kao sirove dimenzije): `iba.representation: raw` sa linearnim modelom,
LightGBM-om, XGBoost-om, EBM-om (Explainable Boosting Machine; `ebm`: 4 ponavljanja sa uzorkovanjem i 10 interakcija;
`ebm_full`: podrazumevana podešavanja biblioteke interpret), stablom odlučivanja (`tree`; dubina 4 i 50 redova po listu
ako nije podešeno), RuleFit-om (`rulefit`; 30 pravila ako nije podešeno) ili simboličkom regresijom (`symreg`:
gplearn, 1.000 programa kroz 20 generacija, učenje na najviše 5.000 redova); `lasso` (L1 izbor promenljivih, pa
linearni model); `pca` i `group_pca` (jedna glavna komponenta po grupi); i za više klasa `raw_about` (linearni model
nad istim atributima "oko" koje koriste formule, bez formula). Instaliraju se sa `pip install -e ".[baselines]"`.

## 3. Podaci i zadaci

### 3.1 Zadaci

Dvadeset dva zadatka na šesnaest javnih skupova podataka. Svaki domen ima **prvi skup podataka**, na kome su
konfiguracije podešavane, i, gde je postojao, **drugi skup podataka** koji nije učestvovao ni u jednom izboru (ETTh1 →
ETTh2, Jena → Peking, SKAB → SMD i PSM, zauzetost prostorije → potrošnja uređaja, usevi → Dry Bean). StockNet (finansije sa
tvitovima) i dva skupa sa više oznaka dodati su kao posebni testovi. Oznaka zadatka je ime koje se koristi u svim
tabelama rezultata. Tabelu iz podataka pravi [`scripts/task_table.py`](scripts/task_table.py).

<!-- tasks:start -->
| zadatak | domen | skup podataka | predviđa | metrika | redova razvoj / test | ulazi (grupe) | test skup čine | eksperimenti |
|---|---|---|---|---|---|---|---|---|
| ett_change | energetika | transformator ETTh1 | promena temperature ulja za 6 h | RMSE ↓ | 14.795 / 2.613 | 11 (5) | poslednji period | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| ett_rise | energetika | transformator ETTh1 | veliki rast temperature ulja (gornjih 20%) | log-gubitak ↓ | 14.795 / 2.613 | 11 (5) | poslednji period | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| ett2_change | energetika | transformator ETTh2 | promena temperature ulja za 6 h | RMSE ↓ | 14.795 / 2.613 | 11 (5) | poslednji period | E13, E15, E17, E22 |
| ett2_rise | energetika | transformator ETTh2 | veliki rast temperature ulja (gornjih 20%) | log-gubitak ↓ | 14.795 / 2.613 | 11 (5) | poslednji period | E13, E15, E17, E22 |
| jena_change | meteorologija | meteorološka stanica Jena | promena temperature za 6 h | RMSE ↓ | 59.505 / 10.506 | 19 (5) | poslednji period | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| jena_frost | meteorologija | meteorološka stanica Jena | mraz u narednih 24 h | log-gubitak ↓ | 59.505 / 10.506 | 19 (5) | poslednji period | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| beijing_change | meteorologija | Peking, Aotizhongxin | promena temperature za 6 h | RMSE ↓ | 29.760 / 5.256 | 17 (6) | poslednji period | E13, E15, E17 |
| beijing_frost | meteorologija | Peking, Aotizhongxin | mraz u narednih 24 h | log-gubitak ↓ | 29.760 / 5.256 | 17 (6) | poslednji period | E13, E15, E17 |
| skab | industrijske anomalije | SKAB, pumpa i ventili | anomalno očitavanje | PR-AUC ↑ | 6.751 / 1.178 | 8 (4) | eksperimenti van učenja | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| smd | industrijske anomalije | SMD, server machine-1-1 | anomalno očitavanje | PR-AUC ↑ | 24.207 / 4.272 | 32 (1) | poslednji period | E13, E15, E17 |
| psm | industrijske anomalije | PSM, metrike servera (eBay) | anomalno očitavanje | PR-AUC ↑ | 74.664 / 13.177 | 25 (1) | poslednji period | E13, E15, E17, E21, E23, E25 |
| occupancy | zgrade | Zauzetost kancelarije (UCI) | prostorija je zauzeta | log-gubitak ↓ | 8.143 / 12.417 | 8 (4) | dva zadata perioda | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| appliances_change | zgrade | Potrošnja uređaja (UCI) | promena potrošnje u narednom satu | RMSE ↓ | 16.759 / 2.959 | 30 (12) | poslednji period | E13, E15, E17 |
| appliances_spike | zgrade | Potrošnja uređaja (UCI) | veliki rast potrošnje (gornjih 20%) | log-gubitak ↓ | 16.759 / 2.959 | 30 (12) | poslednji period | E13, E15, E17 |
| crop | poljoprivreda | Preporuka useva | koji od 22 useva odgovara parceli | log-gubitak ↓ | 1.870 / 330 | 7 (2) | stratifikovani uzorak | E0–E10, E12–E14, E16, E17, E19, E20, E23–E25 |
| drybean | poljoprivreda | Dry Bean (UCI) | koja od 7 sorti pasulja | log-gubitak ↓ | 11.569 / 2.042 | 16 (3) | stratifikovani uzorak | E13, E15, E17, E24 |
| dsads | aktivnost, multimodalno | DSADS, 5 inercijalnih senzora na telu + reprezentacija pokreta | koja od 19 aktivnosti | log-gubitak ↓ | 6.840 / 2.280 | 90 + 16 embedding (15 + emb) | osobe van učenja | E0–E10, E12–E14, E16, E17, E19, E20, E23–E25 |
| skippd | solarna energija, multimodalno | SKIPP'D, slike neba + vremenska prognoza | snaga panela 15 min unapred | RMSE ↓ | 10.616 / 1.773 | 18 + 64 embedding (4 + emb) | dani van učenja | E0–E10, E12–E14, E17, E19, E20, E23, E25 |
| stocknet_up | finansije, tekst | StockNet: 88 akcija + tvitovi | akcija sutra zatvara više | log-gubitak ↓ | 22.883 / 3.720 | 14 + 32 embedding (7 + emb) | test period iz rada | E11, E17 |
| stocknet_size | finansije, tekst | StockNet: 88 akcija + tvitovi | veličina sutrašnje promene | RMSE ↓ | 37.834 / 5.568 | 14 + 32 embedding (7 + emb) | test period iz rada | E11, E17 |
| emotions | više oznaka | Emocije u muzici (MULAN) | koje od 6 emocija pesma izaziva (više njih) | log-gubitak ↓ | 504 / 89 | 72 (9) | stratifikovani uzorak | E17, E18, E26 |
| yeast | više oznaka | Geni kvasca (MULAN) | koje od 14 funkcija gen ima (više njih) | log-gubitak ↓ | 2.054 / 363 | 103 (1) | stratifikovani uzorak | E17, E18, E26 |
<!-- tasks:end -->

| izvor | skup podataka | licenca |
|---|---|---|
| `ett`, `ett2` | [ETDataset](https://github.com/zhouhaoyi/ETDataset), električni transformatori, po satu (Zhou i dr., AAAI 2021) | CC BY-ND 4.0 |
| `jena` | meteorološka stanica Jena (MPI-BGC), po satu 2009–16 | slobodno za istraživanje |
| `beijing` | [Beijing multi-site air quality](https://archive.ics.uci.edu/dataset/501) (UCI), stanica Aotizhongxin | CC BY 4.0 |
| `skab` | [SKAB](https://github.com/waico/SKAB), ispitna instalacija pumpe i ventila (Skoltech) | GPL-3.0 |
| `smd` | [Server Machine Dataset](https://github.com/NetManAIOps/OmniAnomaly) (OmniAnomaly), machine-1-1 | MIT |
| `psm` | [Pooled Server Metrics](https://github.com/eBay/RANSynCoders) (eBay; Abdulaal i dr., KDD 2021), test deo | BSD-3-Clause |
| `occupancy` | [Occupancy detection](https://archive.ics.uci.edu/dataset/357) (UCI) | CC BY 4.0 |
| `appliances` | [Appliances energy prediction](https://archive.ics.uci.edu/dataset/374) (UCI) | CC BY 4.0 |
| `crop` | preporuka useva (hranljive materije u zemljištu i klima), kopija na Hugging Face-u | nije navedena |
| `drybean` | [Dry Bean](https://archive.ics.uci.edu/dataset/602) (UCI) | CC BY 4.0 |
| `dsads` | [Daily and sports activities](https://archive.ics.uci.edu/dataset/256) (UCI) + reprezentacija pokreta | CC BY 4.0 |
| `skippd` | SKIPP'D (Stanford): slike neba, snaga panela i vremenska prognoza, preko [skycast](https://github.com/aleksa-r/skycast) | CC BY 4.0 |
| `stocknet` | [StockNet](https://github.com/yumoxu/stocknet-dataset): cene i tvitovi (Xu i Cohen, ACL 2018) + FinBERT / BGE reprezentacije | MIT |
| `emotions`, `yeast` | [MULAN skupovi sa više oznaka](https://mulan.sourceforge.net/datasets-mlc.html) | za istraživanje |
| `csv` | vaš fajl | vaša |

Svi se preuzimaju pri prvoj upotrebi (keš u `~/.cache/ibalab`), osim multimodalnih okvira i StockNet-a, koji dolaze uz
paket. Reprezentacije slika neba i pokreta potiču iz modela naučenih u srodnim projektima
[skycast](https://github.com/aleksa-r/skycast) (konvoluciona mreža za slike neba) i
[motionprint](https://github.com/aleksa-r/motionprint) (varijacioni autoenkoder za pokret), samo na podacima izvan
redova korišćenih ovde ([`scripts/build_multimodal.py`](scripts/build_multimodal.py)); reprezentacije tvitova su
FinBERT i BGE-small vektori rečenica, svedeni glavnim komponentama naučenim pre test perioda
([`scripts/build_stocknet.py`](scripts/build_stocknet.py)).

### 3.2 Kako je modelovan svaki zadatak

Svaki zadatak modeluje se na isti način, sa tri IBA konfiguracije i modelima za poređenje, sve na istim podelama:

* **IBA podrazumevani**: atributi po rangu, ekspertske grupe, najviše dva literala, bez pretrage, linearni model.
* **IBA čitljivi**: jedna formula po grupi i linearni model iznad njih. Na prvih devet zadataka **podešen** je u
  razvoju (E9, E10, E16, E20: svaka kombinacija skaliranja atributa, grupisanja, granice broja literala, transformacija,
  modela iznad formula i pretrage); na drugim skupovima podataka i zadacima sa više oznaka to je **jedan recept zadat
  unapred** (min-max atributi, granica ⌈√n⌉ literala, transformacije birane po grupi, za klase formule po klasi sa
  atributima "oko" i logaritamskom vezom, grupe iz klasterovanja gde skup nema imenovane grupe); na StockNet-u to je
  konfiguracija izabrana u njegovom sopstvenom razvoju (E11).
* **IBA najbolji**: najbolja razvojna konfiguracija bilo koje vrste; može imati jednu promenljivu po grupi ili
  boosting model iznad formula, pa nije uvek čitljiva.
* **Modeli za poređenje** nad istim promenljivama. Na prvih devet zadataka podešeni su na istim razvojnim podelama
  (E19: skup transformacija × glavni hiperparametri); drugde zadržavaju standardna podešavanja, kao i IBA recept.

Tabela navodi šta je potvrđeno na test skupu ([`scripts/setup_table.py`](scripts/setup_table.py) je čita iz
specifikacija eksperimenata).

<!-- setups:start -->
| zadatak | čitljivi IBA (potvrđen) | najbolji IBA ukupno (potvrđen) | modeli za poređenje |
|---|---|---|---|
| ett_change | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linearni | jedna promenljiva po grupi; rang; ≤3 literala; raw+diff+zscore; bez pretrage; XGBoost (dubina 3, lr 0,03, stabala 200) | laso (raw+diff); LightGBM (raw+diff+zscore; listova 7, lr 0,03, stabala 200); linearni (raw); RuleFit (raw+diff+zscore; pravila 30); SR (raw; parsimonija 0,001); stablo (raw+diff+zscore; dubina 3, list 20); XGBoost (raw+diff+zscore; dubina 3, lr 0,03, stabala 200) |
| ett_rise | grupe iz klasterovanja (hijerarhijsko); rang; ≤3 literala; raw+diff+zscore; bez pretrage; linearni | jedna promenljiva po grupi; min-max; ≤3 literala; raw+diff+zscore; bez pretrage; linearni (C 10) | laso (raw+diff+zscore; C 0,01); LightGBM (raw+diff+zscore; listova 7, lr 0,03, stabala 200); linearni (raw+diff; C 0,1); RuleFit (raw+diff; pravila 60); SR (raw+diff+zscore; parsimonija 0,0005); stablo (raw+diff+zscore; dubina 3, list 100); XGBoost (raw+diff+zscore; dubina 3, lr 0,03, stabala 200) |
| jena_change | grupe iz klasterovanja (VARCLUS); min-max; ≤√n literala; raw+diff; PSO pretraga (3 semena); dva iskaza po grupi; linearni | jedna promenljiva po grupi; rang; ≤√n literala; raw+diff; bez pretrage; LightGBM (listova 31, lr 0,03, stabala 600) | laso (raw+diff+zscore); LightGBM (raw+diff+zscore; listova 31, lr 0,03, stabala 600); linearni (raw+diff+zscore); RuleFit (raw+diff+zscore; pravila 60); SR (raw; parsimonija 0,003); stablo (raw+diff; dubina 6, list 100); XGBoost (raw+diff+zscore; dubina 6, lr 0,03, stabala 600) |
| jena_frost | grupe iz klasterovanja (hijerarhijsko); min-max; ≤2 literala; transformacije se biraju po grupi; DE pretraga (3 semena); dva iskaza po grupi; linearni (C 10) | grupe iz klasterovanja (hijerarhijsko); min-max; ≤2 literala; transformacije se biraju po grupi; DE pretraga (3 semena); dva iskaza po grupi; linearni (C 10) | laso (raw+diff+zscore; C 0,2); LightGBM (raw+diff; listova 7, lr 0,03, stabala 200); linearni (raw+diff+zscore; C 0,1); RuleFit (raw; pravila 60); SR (raw; parsimonija 0,0005); stablo (raw+diff; dubina 4, list 20); XGBoost (raw+diff+zscore; dubina 3, lr 0,03, stabala 200) |
| skab | ekspertske grupe; rang; ≤3 literala; raw; bez pretrage; linearni (C 0,1) | jedna promenljiva po grupi; min-max; ≤3 literala; raw+rolling_std+diff; bez pretrage; LightGBM (listova 31, lr 0,1, stabala 600) | laso (raw; C 0,01); LightGBM (raw+rolling_std+diff; listova 7, lr 0,03, stabala 200); linearni (raw; C 0,1); RuleFit (raw+rolling_std+diff; pravila 30); SR (raw; parsimonija 0,003); stablo (raw+rolling_std+diff; dubina 6, list 100); XGBoost (raw+rolling_std+diff; dubina 3, lr 0,03, stabala 200) |
| occupancy | ekspertske grupe; min-max; ≤3 literala; raw+diff; bez pretrage; linearni (C 10) | ekspertske grupe; min-max; ≤√n literala; raw; bez pretrage; XGBoost (dubina 3, lr 0,1, stabala 200) | laso (raw; C 0,05); LightGBM (raw; listova 31, lr 0,03, stabala 600); linearni (raw; C 10); RuleFit (raw; pravila 30); SR (raw; parsimonija 0,0005); stablo (raw+diff; dubina 3, list 20); XGBoost (raw+diff; dubina 3, lr 0,03, stabala 600) |
| crop | grupe iz klasterovanja (k-means); min-max + 'oko'; ≤4 literala; raw; po klasi; bez pretrage; linearni, log-veza, kalibrisano temperaturom | grupe iz klasterovanja (k-means); min-max + 'oko'; ≤4 literala; raw; po klasi; bez pretrage; linearni, log-veza, kalibrisano temperaturom | laso (raw+log; C 0,05); LightGBM (raw; listova 7, lr 0,03, stabala 600); linearni (raw+log; C 10); stablo (raw; dubina 6, list 20); XGBoost (raw; dubina 3, lr 0,1, stabala 200) |
| skippd | ekspertske grupe; min-max; ≤2 literala; raw; reprezentacije: prototipovi; ABC pretraga (3 semena); dva iskaza po grupi; početak iz jezičkog modela; linearni | ekspertske grupe; min-max; ≤2 literala; raw; reprezentacije: prototipovi; ABC pretraga (3 semena); dva iskaza po grupi; početak iz jezičkog modela; linearni | laso (raw); LightGBM (raw; listova 7, lr 0,03, stabala 200); linearni (raw); RuleFit (raw; pravila 30); SR (raw; parsimonija 0,001); stablo (raw; dubina 6, list 100); XGBoost (raw; dubina 3, lr 0,03, stabala 200) |
| dsads | grupe iz klasterovanja (k-means); min-max + 'oko'; ≤√n literala; raw; reprezentacije: prototipovi; po klasi; bez pretrage; linearni (C 0,1), log-veza, kalibrisano temperaturom | grupe iz klasterovanja (k-means); min-max + 'oko'; ≤√n literala; raw; reprezentacije: prototipovi; po klasi; bez pretrage; linearni (C 0,1), log-veza, kalibrisano temperaturom | laso (raw; C 0,2); LightGBM (raw; listova 7, lr 0,1, stabala 600); linearni (raw; C 0,1); stablo (raw; dubina 6, list 100); XGBoost (raw; dubina 3, lr 0,03, stabala 600) |
| ett2_change | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linearni | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linearni | standardna podešavanja |
| ett2_rise | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linearni | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linearni | standardna podešavanja |
| beijing_change | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linearni | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linearni | standardna podešavanja |
| beijing_frost | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linearni | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linearni | standardna podešavanja |
| smd | grupe iz klasterovanja (VARCLUS); min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linearni | grupe iz klasterovanja (VARCLUS); min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linearni | standardna podešavanja |
| psm | grupe iz klasterovanja (VARCLUS); min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linearni | grupe iz klasterovanja (VARCLUS); min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linearni | standardna podešavanja |
| appliances_change | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linearni | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linearni | standardna podešavanja |
| appliances_spike | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; bez pretrage; linearni | ekspertske grupe; min-max; ≤√n literala; transformacije se biraju po grupi; ABC pretraga (3 semena); linearni | standardna podešavanja |
| drybean | ekspertske grupe; min-max + 'oko'; ≤√n literala; raw; po klasi; bez pretrage; linearni, log-veza | ekspertske grupe; min-max + 'oko'; ≤√n literala; raw; po klasi; ABC pretraga (3 semena); linearni, log-veza | standardna podešavanja |
| stocknet_up | ekspertske grupe; min-max; ≤2 literala; raw; reprezentacije: prototipovi; ABC pretraga (3 semena); linearni | – | standardna podešavanja |
| stocknet_size | ekspertske grupe; min-max; ≤2 literala; raw; reprezentacije: prototipovi; ABC pretraga (3 semena); linearni | – | standardna podešavanja |
| emotions | ekspertske grupe; min-max; ≤√n literala; raw; bez pretrage; linearni | ekspertske grupe; min-max; ≤√n literala; raw; ABC pretraga (3 semena); linearni | standardna podešavanja |
| yeast | grupe iz klasterovanja (VARCLUS); min-max; ≤√n literala; raw; bez pretrage; linearni | grupe iz klasterovanja (VARCLUS); min-max; ≤√n literala; raw; ABC pretraga (3 semena); linearni | standardna podešavanja |
<!-- setups:end -->

U poslednjoj koloni uz svaki model za poređenje stoje transformacije i podešavanja izabrani u njegovom podešavanju;
EBM svuda radi sa svoja dva fiksna podešavanja (§2).

## 4. Eksperimenti

Svaki eksperiment je YAML specifikacija u [`experiments/`](experiments) koja se razvija u skupove podataka ×
varijante × semena; izvršilac ih pokreće paralelno, nastavlja posle prekida i preskače završene studije po otisku
njihove konfiguracije. Svaki ima izveštaj u [`docs/results/`](docs/results) (na engleskom) sa uparenim testovima na
istim test redovima.

```bash
python -m ibalab.experiments run experiments/E12_confirmation.yaml --jobs 4
python -m ibalab.experiments report experiments/E12_confirmation.yaml   # -> docs/results/E12_confirmation_confirmation.md
```

Konačni rezultati počivaju na ovim eksperimentima:

| oznaka | faza | šta radi | izveštaj |
|---|---|---|---|
| E9, E16 | razvoj | Podešava IBA konfiguraciju po zadatku na prvih devet zadataka: svaka kombinacija skaliranja atributa (2) × grupisanja (ekspertske, jedna po promenljivoj, četiri metoda klasterovanja) × granice broja literala (3) × modela iznad formula (3) × transformacija ili načina korišćenja reprezentacija; za više klasa i atributi "oko" i logaritamska veza | [E9](docs/results/E9_tuning_summary.md), [E16](docs/results/E16_multiclass_tuning_development.md) |
| E10 | razvoj | Uzima tri najbolje čitljive konfiguracije i najbolju ukupno za svaki zadatak; dodaje pretragu kolonijom pčela (3 semena), transformacije birane po grupi i početak iz jezičkog modela | [E10](docs/results/E10_search_development.md) |
| E20 | razvoj | Šire područje pretrage za izabranu čitljivu konfiguraciju: ABC, PSO i DE (po 3 semena), dva iskaza po grupi sa dvostrukim budžetom, i atributi "oko" za binarne zadatke | [E20](docs/results/E20_search_space_development.md) |
| E19 | razvoj | Podešava modele za poređenje na istim podelama: skup transformacija × glavni hiperparametri | [E19](docs/results/E19_baseline_tuning_summary.md) |
| E23 | razvoj, potvrda | Podešava model iznad izabranih IBA konfiguracija sa mrežama modela za poređenje (C logističke regresije; podešavanja za LightGBM i XGBoost) | [E23–E26](docs/results/EXTENSIONS.md#e23-the-model-on-top-tuned) |
| E24 | razvoj, potvrda | Ograničava i kalibriše log vezu modela po klasama sa iskazima "oko": donja granica svakog iskaza × temperatura × C | [E24](docs/results/EXTENSIONS.md#e24-bounding-and-calibrating-the-log-link) |
| E12 | potvrda | Izabrane IBA konfiguracije i modeli za poređenje (podešeni i standardni) na test skupu prvih devet zadataka | [E12](docs/results/E12_confirmation_confirmation.md) |
| E15 | razvoj, potvrda | Drugi skupovi podataka (ETTh2, Peking, SMD, PSM, potrošnja uređaja, Dry Bean): jedan recept zadat pre nego što su viđeni | [E15](docs/results/E15_second_datasets_confirmation_confirmation.md) |
| E11 | razvoj, potvrda | StockNet: cene i tvitovi (broj tvitova, FinBERT sentiment, FinBERT i BGE reprezentacije kao prototipovi) | [E11](docs/results/E11_stocknet_confirmation.md), [modeli za poređenje](docs/results/E11_stocknet_baselines_confirmation.md) |
| E21 | razvoj, potvrda | PSM podešen (dodato posle neuspeha recepta zadatog unapred): IBA mreža i modeli za poređenje podešeni na razvojnim podelama PSM-a, pa jednom test skup | [E21](docs/results/E21_psm_tuning_confirmation_confirmation.md) |
| E22 | potvrda | Potvrđeni iskazi sa ETTh1 primenjeni bez izmena na ETTh2 (iste promenljive); ponovo se uče samo skaliranje i težine | [E22](docs/results/E22_rule_transfer_confirmation.md) |
| T0–T4 | razvoj, potvrda, uzastopni prozori | Studija 2, preregistrovana: iskazi zadatog recepta preneti sa jednog skupa podataka na drugi sa istim promenljivama (SMD machine-1-1 → 27 mašina, Peking Aotizhongxin → 11 stanica, ETTh1 → ETTh2, ETTm1 → ETTm2, SKAB valve1 → valve2 → other), sa zamrznutim ili ponovo naučenim težinama, prema sopstvenom receptu cilja, mreži podešenoj na cilju, podrazumevanom IBA modelu i linearnom modelu | [Studija 2](docs/STUDY2_TRANSFER.sr.md), [sažetak](docs/results/STUDY2_summary.md) |
| E18 | razvoj, potvrda | Zadaci sa više oznaka (Emotions, Yeast), binarnom relevantnošću (poseban model za svaku oznaku) | [E18](docs/results/E18_multilabel_confirmation_confirmation.md) |
| E13 | uzastopni prozori | Potvrđene konfiguracije na tri uzastopna prozora test skupa umesto jednog | [E13](docs/results/E13_rolling_summary.md) |
| E14 | potvrda | Deset semena pretrage, na dve mašine | [E14](docs/results/E14_seeds_confirmation.md) |
| E17 | razvoj | Merenje interpretabilnosti: veličina, stabilnost kroz podele i semena, vernost | [E17](docs/results/E17_interpretability.md) |
| E25 | razvoj, potvrda | Formule konsenzusa: glasanje formula izabranih na pet delova redova za učenje, radi stabilnosti | [E25](docs/results/EXTENSIONS.md#e25-consensus-formulas) |
| E26 | razvoj, potvrda | Više oznaka sa jednim skupom formula zajedničkim za sve oznake, svaka oznaka sa sopstvenim težinama | [E26](docs/results/EXTENSIONS.md#e26-formulas-shared-across-labels) |
| E27 | razvoj | Više iskaza od jedne konjunkcije po grupi: dopunjeni na ostatku (unutar grupa ili preko njih), ili izabrani sa lasso putanje | [E27](docs/results/E27_statement_growth_development.md), [pregled](docs/results/METHOD_PILOTS.md) |
| E28 | razvoj | Kopula naučena na redovima za učenje kao generalizovani proizvod | [E28](docs/results/E28_copula_development.md) |
| E29 | razvoj | "x je iznad t", blagi pragovi na naučenim tačkama preseka; "oko" sa težim repovima | [E29](docs/results/E29_attribute_shapes_development.md) |
| E30 | razvoj, potvrda | Atributi sa pragom × dopunjeni iskazi, najbolja kombinacija po zadatku pokrenuta jednom na test skupu | [E30](docs/results/METHOD_PILOTS.md#on-the-hold-out-e30-run-once) |

Eksperimenti E0–E8 odredili su prvi dizajn, jedan izbor za drugim, i opisani su sa svojim rezultatima u
[docs/HISTORY.md](docs/HISTORY.md).

## 5. Rezultati

<!-- results:start -->
Svaki broj u ovom odeljku potiče od podataka koji nisu učestvovali ni u jednom izboru (§1.6): od test skupa svakog
zadatka, korišćenog jednom po konfiguraciji. Tabele iz fajlova sa rezultatima piše
[`scripts/results_glance.py`](scripts/results_glance.py), pa ne mogu da se razilaze sa izveštajima u
[`docs/results/`](docs/results).

**Kako je poređenje ostalo pošteno.** Svi modeli vide iste redove, iste podele i iste promenljive (kolone izabranih
grupa sa njihovim transformacijama; reprezentacije kao sirove dimenzije). Na prvih devet zadataka IBA konfiguracije su
birane iz velike razvojne mreže (E9, E10, E16, E20), pa su i modeli za poređenje podešeni na istim razvojnim podelama
(E19: skup transformacija × glavni hiperparametri, 702 pokretanja), i u tabelama ispod je podešena verzija. Model
iznad IBA iskaza zatim je podešen sa istim mrežama (E23: C iz {0,1; 1; 10} za logističku regresiju, istih osam
podešavanja za LightGBM ili XGBoost; ridž regresija sama bira kaznu i za IBA i za linearni model nad sirovim
promenljivama), a za modele po klasama sa iskazima "oko" i njihova log veza (E24), sve na razvojnim podelama; tabele
koriste ta podešavanja. IBA mreža je ipak bila veća (oko 250 do 1.100 razvojnih pokretanja po zadatku, prema 1 do 24
podešavanja po modelu za poređenje; ridž i laso regresija same biraju kaznu), a EBM radi sa dva fiksna podešavanja
(podrazumevanim u biblioteci interpret i lakšim), jer jedno učenje sa podrazumevanim podešavanjima traje i do 1,5 sata. Na drugim skupovima
podataka i zadacima sa više oznaka ništa nije podešavano: jedan IBA recept zadat unapred, prema modelima za poređenje
sa standardnim podešavanjima.

### 5.1 Rezultati na test skupu po zadatku

**IBA podrazumevani** je nepodešeni model (§3.2), **IBA čitljivi** jedna formula po grupi sa linearnim modelom, kako
je izabrano u razvoju, **IBA najbolji** najbolja razvojna konfiguracija bilo koje vrste, a **čitljivi, 3 prozora**
čitljivi model na tri prozora test skupa (E13, srednja vrednost ± standardna devijacija; §5.5). **Najbolji drugi
interpretabilni ¹** je najbolji od lasa, stabla odlučivanja, RuleFit-a, simboličke regresije i dva EBM podešavanja,
**linearni** je linearni model nad istim promenljivama, a **boosting ¹** bolji od LightGBM-a i XGBoost-a. Najbolja
vrednost u svakom redu je podebljana.

<!-- glance:start -->
| zadatak | metrika | IBA podrazumevani | IBA čitljivi | IBA najbolji | čitljivi, 3 prozora | najbolji drugi interpretabilni ¹ | linearni | boosting ¹ |
|---|---|---|---|---|---|---|---|---|
| crop | log-gubitak ↓ | 0,229 | 0,128 | 0,128 | 0,128 ± 0,049 | **0,121** (EBM podrazumevani) | 0,168 | 0,148 (LightGBM) |
| dsads | log-gubitak ↓ | 0,493 | 0,379 | 0,379 | 0,379 ± 0,191 | 0,293 (EBM podrazumevani) | **0,263** | 0,446 (LightGBM) |
| ett_change | RMSE ↓ | 1,471 | 1,466 | 1,478 | 1,456 ± 0,145 | **1,403** (RuleFit) | 1,671 | 1,562 (XGBoost) |
| ett_rise | log-gubitak ↓ | 0,359 | 0,376 | 0,365 | 0,374 ± 0,003 | **0,338** (SR) | 0,395 | 0,365 (XGBoost) |
| jena_change | RMSE ↓ | 2,635 | 2,328 | 1,709 | 2,322 ± 0,121 | 1,832 (EBM podrazumevani) | 2,199 | **1,610** (XGBoost) |
| jena_frost | log-gubitak ↓ | 0,204 | 0,201 | 0,201 | 0,198 ± 0,125 | 0,196 (laso) | 0,195 | **0,185** (XGBoost) |
| occupancy | log-gubitak ↓ | 0,134 | 0,05955 | 0,119 | 0,07831 ± 0,02226 | **0,05335** (SR) | 0,07697 | 0,102 (LightGBM) |
| skab | PR-AUC ↑ | 0,361 | 0,364 | 0,396 | 0,337 ± 0,145 | **0,635** (RuleFit) | 0,360 | 0,418 (LightGBM) |
| skippd | RMSE ↓ | 3,919 | 3,637 | 3,637 | 3,298 ± 1,838 | **3,560** (laso) | 3,657 | 3,560 (LightGBM) |
| appliances_change ² | RMSE ↓ | 0,366 | 0,357 | 0,350 | 0,350 ± 0,053 | **0,318** (RuleFit) | 0,334 | 0,376 (LightGBM) |
| appliances_spike ² | log-gubitak ↓ | 0,392 | 0,383 | 0,386 | 0,390 ± 0,053 | 0,362 (stablo) | 0,384 | **0,360** (XGBoost) |
| beijing_change ² | RMSE ↓ | 2,690 | 2,688 | 2,676 | 2,674 ± 0,120 | 2,261 (EBM podrazumevani) | 2,443 | **2,026** (LightGBM) |
| beijing_frost ² | log-gubitak ↓ | 0,128 | 0,125 | 0,122 | 0,186 ± 0,045 | 0,120 (laso) | **0,120** | 0,130 (XGBoost) |
| drybean ² | log-gubitak ↓ | 0,197 | 0,189 | 0,186 | 0,189 ± 0,001 | 0,166 (EBM podrazumevani) | 0,195 | **0,164** (XGBoost) |
| ett2_change ² | RMSE ↓ | 4,094 | 4,023 | 3,949 | 4,000 ± 0,436 | 3,451 (stablo) | 4,011 | **2,973** (XGBoost) |
| ett2_rise ² | log-gubitak ↓ | 0,243 | 0,230 | 0,235 | 0,229 ± 0,011 | 0,207 (SR) | 0,217 | **0,190** (XGBoost) |
| psm ² | PR-AUC ↑ | 0,543 | 0,279 | 0,304 | 0,385 ± 0,308 | **0,562** (laso) | 0,562 | 0,519 (XGBoost) |
| smd ² | PR-AUC ↑ | 0,001355 | **0,09162** | 0,0572 | 0,183 ± 0,236 | 0,01108 (stablo) | 0,007099 | 0,007901 (LightGBM) |
| stocknet_size ³ | RMSE ↓ | 0,01108 | 0,01094 | 0,01094 |  | 0,01091 (RuleFit) | 0,01095 | **0,01087** (XGBoost) |
| stocknet_up ³ | log-gubitak ↓ | 0,691 | 0,694 | 0,694 |  | **0,680** (stablo) | 0,690 | 0,765 (LightGBM) |
| emotions ⁴ | log-gubitak ↓ | 0,412 | 0,425 | 0,418 |  | **0,372** (EBM) | 0,441 | 0,375 (XGBoost) |
| yeast ⁴ | log-gubitak ↓ | 0,480 | 0,450 | 0,453 |  | **0,423** (EBM) | 0,459 | 0,424 (XGBoost) |
<!-- glance:end -->

¹ Najbolji od više modela, izabran na samom test skupu, pa su ove kolone ulepšane; svaka IBA kolona izabrana je pre
korišćenja test skupa. EBM podrazumevani = podrazumevana podešavanja biblioteke interpret, EBM = lakše podešavanje,
SR = simbolička regresija. ² Drugi skupovi podataka: IBA recept je zadat pre nego što su podaci viđeni (E15).
³ StockNet: konfiguracije izabrane u njegovom sopstvenom razvoju (E11). ⁴ Više oznaka: prosečan log-gubitak po
oznakama (E18).

![Rezultati na test skupu: svaki model u odnosu na najbolji model nad sirovim promenljivama](docs/figures/confirmation_sr.png)

### 5.2 Čitljivi IBA prema svakom modelu

Za svaki drugi model: na koliko test skupova je čitljivi IBA model bolji ili lošiji, i medijana relativne razlike
(+ = IBA bolji). [HEAD_TO_HEAD.md](docs/results/HEAD_TO_HEAD.md) daje i ostala poređenja: najbolju IBA konfiguraciju
prema svakom modelu, poređenja po vrsti zadatka, posebno za podešene zadatke i za recept zadat unapred, upareni
testovi na istim test redovima, razlike zadatak po zadatak i poređenje sa nepodešenim modelima.

<!-- h2h:start -->
| čitljivi IBA protiv | zadataka | IBA bolji | IBA lošiji | medijana razlike (+ = IBA bolji) |
|---|---|---|---|---|
| IBA podrazumevani | 22 | 18 | 4 | +2,2 % |
| linearni model | 22 | 12 | 10 | +0,1 % |
| laso | 22 | 6 | 16 | -2,8 % |
| stablo odlučivanja | 22 | 11 | 11 | -0,3 % |
| RuleFit | 19 | 10 | 9 | +2,9 % |
| simbolička regresija | 19 | 11 | 8 | +1,1 % |
| EBM (lakša podešavanja) | 22 | 11 | 11 | +3,6 % |
| EBM (podrazumevana podešavanja) | 22 | 13 | 9 | +9,3 % |
| LightGBM | 22 | 8 | 14 | -1,3 % |
| XGBoost | 22 | 9 | 13 | -4,7 % |
| linearni model na atributima „oko“ | 3 | 1 | 2 | -0,4 % |
<!-- h2h:end -->

### 5.3 Šta kažu čitljivi modeli

Čitljivi model je nekoliko ponderisanih iskaza, po jedan za svaku grupu. Dva primera, naučena na svim razvojnim
redovima i potvrđena na test skupu; svaka težina se odnosi na standardizovanu vrednost iskaza, pa su težine uporedive
unutar modela. Formule svih zadataka navedene su u [izveštaju
E12](docs/results/E12_confirmation_confirmation.md#formulas-of-tuned_readable-final-split).

**Occupancy** (da li je kancelarija zauzeta; log-gubitak 0,059 na test skupu):

| grupa | iskaz | težina |
|---|---|---|
| svetlo | osvetljenost je visoka | +3,25 |
| vazduh | CO₂ je visok | +1,33 |
| kalendar | radni je dan I kosinus sata NIJE visok (nije noć) | +0,80 |
| toplota | temperatura je visoka | −0,94 |

Prva tri iskaza čitaju se onako kako se očekuje. Negativna težina temperature, kada su osvetljenost i CO₂ već poznati,
vrsta je nalaza koju čitalac može da proveri na samoj zgradi umesto da ga prihvati na poverenje.

**SKIPP'D** (snaga solarnih panela 15 minuta unapred, iz kamere neba, vremenske prognoze i nedavne snage; RMSE 3,64 na
test skupu, prosek tri semena pretrage; iskazi su iz semena 0). Ova konfiguracija dozvoljava dva iskaza po grupi (E20):

| grupa | iskaz | težina |
|---|---|---|
| vedro nebo | snaga pri vedrom nebu za 15 minuta je visoka | +4,69 |
| vedro nebo (2) | snaga pri vedrom nebu sada je visoka | −1,86 |
| istorija snage | snaga je sada visoka | +3,07 |
| istorija snage (2) | indeks vedrog neba NIJE porastao u poslednjih 10 minuta | +0,30 |
| slika neba | nebo NE liči na prototip 2 | +0,85 |
| slika neba (2) | nebo NE liči na prototip 3 | −0,97 |
| sunce | kosinus azimuta sunca NIJE visok | +0,44 |

Dva iskaza o vedrom nebu, sa težinama suprotnog znaka, zajedno kažu koliko će se snaga pri vedrom nebu promeniti u
narednih 15 minuta. Slika neba ulazi kao iskazi o tome na koji od četiri naučena prototipa neba liči; aplikacija
opisuje svaki prototip redovima koji su mu najbliži. Pretraga je krenula od formule koju je jezički model predložio iz
opisa promenljivih (E10).

### 5.4 Interpretabilnost, izmerena

Čitljivost je izmerena, a ne pretpostavljena (E17, na razvojnim podelama): **veličina** je ono što čitalac mora da
pročita (literali u svim formulama; ulazi, listovi, pravila ili čvorovi programa kod drugih modela), **stabilnost** je
srednja Žakarova (Jaccard) sličnost objašnjenja, i ulaza koje ono koristi, između razvojnih podela (1 = svaki put
isto), a **vernost** je rang-korelacija između težine člana i porasta gubitka kada se član ukloni (modeli sa linearnim
modelom iznad). Svaki model za poređenje meren je sa podešavanjima sa kojima je potvrđen. Medijane po zadacima:

<!-- interp:start -->
| model | zadataka | medijana veličine | stabilnost objašnjenja | stabilnost ulaza | vernost |
|---|---|---|---|---|---|
| IBA čitljivi | 22 | 11 literala | 0,41 | 0,65 | 0,61 |
| laso | 22 | 17 ulaza | 0,69 | 0,69 | 0,46 |
| stablo odlučivanja | 22 | 15 listova | 0,48 | 0,48 |  |
| RuleFit | 19 | 30 pravila i članova | 0,56 | 0,56 |  |
| simbolička regresija | 19 | 24 čvorova | 0,50 | 0,50 |  |
<!-- interp:end -->

* **Kratak za jedan cilj.** Za jedan cilj čitljivi model ima 1–20 literala (medijana 9), prema medijani od 17 ulaza za
  laso, 15 listova za stablo odlučivanja, oko 30 pravila i članova za RuleFit i 24 čvora za simboličku regresiju. Sa
  posebnim skupom formula za svaku klasu ili oznaku postaje dug: Dry Bean 31 literal, Emotions 120, crop 130, Yeast 606
  i DSADS 725; svaki skup je kratak, ali skupova za čitanje je mnogo.
* **Veran.** Iskaz sa najvećom težinom je i onaj čije uklanjanje najviše šteti u 74 % podela (laso: 54 %), a
  rang-korelacija između težina i gubitaka pri uklanjanju ima medijanu 0,61 (laso 0,46).
* **Manje stabilan u literalima nego u promenljivama.** Iste promenljive koristi otprilike jednako dosledno kao drugi
  modeli (stabilnost ulaza 0,65, prema 0,48–0,69), ali ih od podele do podele (0,41) i od semena do semena pretrage
  (0,20) slaže u drugačije literale. Dva iskaza po grupi i promenljive anomalije PSM-a to dodatno pogoršavaju (Jena
  change 0,10, PSM 0,12). Sledeći korak su konsenzus formule ili član za stabilnost u pretrazi. EBM nije u
  tabeli: on ima po jednu funkciju oblika za svaki ulaz i njihove interakcije, dakle krivu koju treba pročitati za
  svaki ulaz, a ne iskaz.

### 5.5 Robusnost

* **Tri prozora test skupa (E13).** Svaka potvrđena konfiguracija ponovo je pokrenuta na tri prozora test skupa
  (vremenske serije: uzastopni prozori, svaki učen na svemu pre njega; ostali podaci: tri dela test skupa); kolona
  *čitljivi, 3 prozora* u §5.1 daje srednju vrednost i standardnu devijaciju. Prozori se dosta razlikuju: standardna
  devijacija čitljivog modela preko prozora iznosi medijanski 20 % njegove srednje vrednosti, pa su razlike od nekoliko
  procenata između modela u okviru promena od jednog perioda do drugog. U proseku preko prozora čitljivi model je bolji
  od podrazumevanog IBA modela na 16 od 18 zadataka sa prozorima, a od linearnog modela na 5 (na jednom test skupu na
  9) ([izveštaj E13](docs/results/E13_rolling_summary.md)).
* **Semena i mašine (E14).** Deset semena pretrage formula, na test skupu, na dve mašine: standardna devijacija preko
  semena je 1–2 % metrike (10 % na occupancy, čiji je log-gubitak vrlo mali). Pošto pretraga zaokružuje ocenu na devet
  značajnih cifara, virtuelna mašina na Apple silicon procesoru i x86 mašina u oblaku daju isti rezultat za svako seme
  na pet od šest konfiguracija (na crop se razlikuju najviše za 0,0004). Ovo je mereno na konfiguracijama ranijeg
  kruga izbora; crop, jena_change i occupancy sada imaju druge konfiguracije.
* **Koliko je koji izbor važan (E9, E16).** Slika pokazuje, za svaki zadatak, koliko su konfiguracije sa datom opcijom
  u proseku udaljene od najbolje konfiguracije zadatka (zaostatak za najboljim, regret). Granica broja literala gotovo
  da nije važna (svaki red je skoro konstantan preko L2, L3 i √n), a skaliranje je malo važno; najviše su važni
  grupisanje i model iznad formula, i to različito od zadatka do zadatka. U proseku su ekspertske grupe najbolje na
  DSADS, occupancy i SKIPP'D, neki metod klasterovanja na crop i oba ETT zadatka, a jedna promenljiva po grupi na Jeni
  i SKAB-u; linearni model iznad formula je u proseku najbolji na pet od devet zadataka.

![Srednji zaostatak za najboljim po opciji i zadatku](docs/figures/tuning_regret_sr.png)

### 5.6 Nalazi

1. **Otprilike tačan kao linearni model nad svim promenljivama, a čitljiv.** Na 22 test skupa čitljivi model je bolji
   od linearnog modela nad istim promenljivama na 12, a lošiji na 10 (medijana razlike +0,1 %), i bolji od
   nepodešenog IBA modela na 18. Svaki njegov ulaz je iskaz koji čitalac može da proveri, a iskaz sa najvećom težinom
   obično je i onaj na koji se model najviše oslanja (§5.4).
2. **Prema drugim interpretabilnim modelima** u ravni je sa podešenim stablom odlučivanja (bolji na 11 od 22
   zadatka), a bolji od RuleFit-a na 10 od 19, od simboličke regresije na 11 od 19 i od dva EBM podešavanja na 11 od 22
   i 13 od 22, ali zaostaje za lasom na 16 od 22 (medijana razlike −2,8 %): linearni model sa L1 izborom nad sirovim
   promenljivama je jak i jednostavan model za poređenje.
3. **Boosting modeli ostaju tačniji**, za medijanu od 1,3 % (podešeni LightGBM, bolji na 14 od 22 zadatka) i 4,7 %
   (XGBoost, 13 od 22), a za mnogo više tamo gde je signal u pragovima i interakcijama: anomalije u SKAB-u (PR-AUC 0,36
   prema 0,64 za RuleFit), promena temperature u Jeni (RMSE 2,33 prema 1,61), u Pekingu i u ETTh2. Na promeni
   temperature u Jeni najbolja razvojna konfiguracija stavila je boosting model iznad formula (IBA najbolji, 1,71 sa
   podešenim parametrima),
   što zatvara veći deo te razlike.
4. **Klase koje žive u pojasevima promenljive (crop).** Sa atributima "oko" i logaritamskom vezom čitljivi model
   dostiže log-gubitak 0,128 i tačnost od 96 % na crop, ispred podešenog linearnog modela (0,168) i LightGBM-a (0,149)
   i blizu EBM-a (0,121). Linearni model nad istim atributima "oko", bez formula, postiže isto (0,128): tačnost dolazi
   od atributa, a formule dodaju čitljivost.
5. **Prevelika sigurnost na novim ljudima (DSADS).** Test skup DSADS-a čine ljudi koji nisu viđeni u učenju. Pod
   logaritamskom vezom proizvod iskaza "oko" ponaša se kao naivni Bajesov klasifikator, koji postaje vrlo siguran kada
   pokreti nove osobe izađu iz opsega ljudi iz učenja: sa prvobitno izabranom konfiguracijom čitljivi model je tačno
   klasifikovao 88 % prozora (podešeni linearni model 92 %) uz log-gubitak 0,51 prema 0,26, a razvojne podele, koje
   takođe izdvajaju ljude, to nisu pokazale (0,17). Jača kazna modela iznad iskaza, izabrana u razvoju zajedno sa
   temperaturom (E24), spušta ga na 0,38 uz tačnost od 89 %; sama temperatura ispada blizu 1, jer ljudi unutar redova
   za učenje deluju međusobno kalibrisano, a donja granica log veze pomaže manje (§5.9). Linearni model ostaje bolji na
   neviđenim ljudima.
6. **Recept zadat unapred (drugi skupovi podataka).** Na devet zadataka šest drugih skupova podataka zadati recept je
   bolji od podrazumevanog IBA modela na osam (svima osim PSM-a), ali od linearnog modela samo na tri
   (appliances_spike, Dry Bean, SMD): bez podešavanja čitljivi model je nešto manje tačan od linearnog.
7. **Anomalije: obećavajuće na SMD-u, ali ne i na PSM-u.** Na SMD-u čitljivi model svih sedam anomalnih redova test
   skupa svrstava među svojih 73 najrizičnija reda od 4.272 (dva na sam vrh), dok svaki drugi model svoju prvu anomaliju
   stavlja tek na 167. mesto ili niže; ali tih sedam redova potiče iz tri anomalna događaja. PSM je dodat kao veći test
   (5.194 anomalna reda u osam događaja u test skupu, 64 događaja u razvojnom delu). U razvoju je čitljivi model tu u
   ravni sa linearnim (PR-AUC 0,39 prema 0,39; LightGBM 0,71), ali na test skupu svi modeli padaju (LightGBM na 0,51,
   linearni na 0,56), a čitljivi pada na 0,28, ispod udela anomalnih redova (0,39), u svakom od tri prozora test
   skupa: iskazi naučeni na ranijim anomalijama na kasnijima pokazuju u pogrešnom smeru. Podešavanje na razvojnim
   podelama samog PSM-a (E21, dodato posle ovog rezultata, i za IBA i za modele za poređenje) podiže čitljivi model
   samo na 0,39, koliki je udeo anomalnih redova, dok podešeni modeli za poređenje dostižu 0,41–0,54. Rezultat sa
   SMD-a se dakle ne prenosi, i anomalije su zadaci na kojima je IBA najslabiji.
8. **Da li se iskazi prenose? (ETTh1 → ETTh2, E22.)** ETTh1 i ETTh2 su dva transformatora sa istih jedanaest
   promenljivih, pa se iskazi sa ETTh1 mogu primeniti na ETTh2 bez izmena, uz ponovno učenje samo skaliranja i težina.
   Za promenu za 6 sati dostižu RMSE 4,08 na test skupu ETTh2, između podrazumevanog modela (4,09) i sopstvenog
   recepta ETTh2 (4,02), a dva najjača iskaza oba modela su ista (*"temperatura ulja NIJE visoka u odnosu na poslednja
   24 sata"*, *"sinus sata, pre sat vremena, je visok"*); za veliki rast lošiji su od podrazumevanog modela (0,249 prema
   0,243). Ostali drugi skupovi podataka ne dele promenljive sa svojim prvim skupom, pa proveravaju recept, a ne iskaze
   (tabela ispod). Studija 2 ([§5.8](#58-studija-2-da-li-se-iskazi-prenose)) postavlja to pitanje na 52 uparena
   prenosa.
9. **Tekst i više oznaka.** Na StockNet-u je smer sledeće promene cene akcije blizu slučajnog za svaki model (tačnost
   47–55 %). Jedini izuzetak, stablo odlučivanja sa 60 %, deli samo po prinosu i volatilnosti tržišta prethodnog dana,
   koje svih 88 akcija dele u istom danu, pa njegov test skup ima samo 64 nezavisna dana. Veličina promene predviđa se
   iz volatilnosti, a ne iz tvitova, i čitljivi model je tu u ravni sa ostalima. Na dva zadatka sa više oznaka bolji
   je od linearnog modela (Yeast 0,450 prema 0,459, Emotions 0,425 prema 0,441), a zaostaje za EBM-om i XGBoost-om
   (0,37–0,42).
10. **Šira pretraga (E20).** Optimizacija rojem čestica i diferencijalna evolucija rade jednako dobro kao kolonija
    pčela, ne bolje (medijana +0,1 % u razvoju). Dva iskaza po grupi poboljšala su izabranu konfiguraciju samo tamo gde
    je pretraga već bila njen deo (Jena change −2,3 %, Jena frost −3,2 %, SKIPP'D −1,5 % u razvoju; na test skupu
    Jena change 2,40 → 2,33, Jena frost 0,203 → 0,201, SKIPP'D 3,63 → 3,64), uz otprilike dvostruko više literala.
    Atributi "oko" ne pomažu binarnim zadacima, čiji događaji leže na jednom kraju promenljive, a ne u pojasu
    ([HISTORY.md](docs/HISTORY.md#a-wider-search-space-e20)).
11. **Podešavanje modela za poređenje** ih je poboljšalo na test skupu tamo gde je standardno podešavanje bilo loše, a
    ponekad pogoršalo drugde (§5, poštenost;
    [HISTORY.md](docs/HISTORY.md#round-2-e9-e10-e16-tuning-the-set-up-per-task)). U odnosu na njihove nepodešene
    verzije ishod čitljivog modela menja se za najviše tri zadatka po modelu
    ([HEAD_TO_HEAD.md](docs/results/HEAD_TO_HEAD.md)).

| prvi skup → drugi skup | zajedničke promenljive | šta drugi skup proverava |
|---|---|---|
| ETTh1 → ETTh2 | svih jedanaest, ista imena, jedinice i zadaci | recept, i same iskaze (E22) |
| Jena → Peking | ista dva zadatka; temperatura, tačka rošenja, pritisak i vetar pod drugim imenima, bez promenljivih vlažnosti | recept |
| SKAB → SMD, PSM | nijedna (senzori pumpe prema anonimnim metrikama servera) | recept |
| occupancy → appliances | samo sat; drugi cilj | recept |
| crop → Dry Bean | nijedna | recept |

### 5.7 Ograničenja

* **Jedan test skup po zadatku.** Svaki broj potvrde potiče iz jednog izdvojenog perioda ili uzorka. Tri uzastopna
  prozora (E13) i upareni testovi u izveštajima pokazuju koliko se on pomera; razlike od nekoliko procenata između
  modela često su u tom opsegu.
* **Malo nezavisnih događaja.** Test skup SMD-a ima 7 anomalnih redova iz 3 događaja, PSM-a 8 događaja, a Emotions 89
  test redova, pa su njihovi brojevi nepouzdani. Detekcija anomalija je ovde postavljena kao nadgledano predviđanje
  označenih anomalija; nenadgledana izolaciona šuma (isolation forest) nad istim promenljivama dostiže PR-AUC 0,54 na
  PSM-u, 0,03 na SMD-u i 0,48 na SKAB-u (nije deo tabela).
* **Drugi skupovi podataka proveravaju recept.** Samo ETTh1 → ETTh2 deli promenljive sa svojim prvim skupom, pa se
  među njima samo tu sami iskazi mogu isprobati (nalaz 8); Studija 2 ([§5.8](#58-studija-2-da-li-se-iskazi-prenose))
  to radi na uparenim skupovima sastavljenim za tu svrhu.
* **Kolone "najbolji od" ulepšavaju modele za poređenje** (fusnota ¹); tabela u §5.2 poredi uvek jedan model sa jednim
  modelom.
* **Budžeti podešavanja se razlikuju.** IBA konfiguracije imale su veću razvojnu mrežu od modela za poređenje (§5,
  poštenost); EBM nije podešavan, a simbolička regresija rađena je samo sa gplearn-om (PySR zahteva Juliju, koja nije
  bila dostupna), učena na najviše 5.000 redova.
* **Početne formule jezičkog modela** izvučene su jednom po zadatku i sačuvane; njihovo rasipanje preko više
  izvlačenja nije mereno.
* **Bez kointegracije.** Svi ciljevi ovde su stacionarni, kao i gotovo svi ulazi; kointegrisana su samo dva para
  ulaza, i svaki par dvaput meri istu stvar, pa početna formula ostaje zasnovana na korelaciji. Za podatke o nivoima
  cena kointegracioni raspon (spread) bi ušao kao transformacija
  ([HISTORY.md](docs/HISTORY.md#should-cointegration-join-correlation-checked-not-added)).
* **Duge formule po klasi.** Sa posebnim skupom formula za svaku klasu, zadatak sa 19 klasa ima 19 skupova iskaza;
  svaki je kratak, ali zajedno su dugi za čitanje. Za više oznaka jedan zajednički skup formula (E26) ima 18–40
  literala umesto 120–606; za klase to još nije isprobano.
* **Stabilnost literala.** Promenljive koje čitljivi model koristi vraćaju se preko podela pouzdanije od samih literala
  (§5.4); jednu formulu treba čitati kao jedan dobar opis, a ne kao jedini. Formule konsenzusa (E25) podižu stabilnost
  samo tamo gde je formule učinila nestabilnim pretraga.
* **Podaci.** Zapis iz Jene ima dve praznine; u 12 od 70.035 redova (0,02 %) promena za 6 sati računata je preko
  praznine ([DESIGN.md](docs/DESIGN.md)). Ponovljivost preko semena i mašina (E14) merena je na konfiguracijama
  ranijeg kruga izbora.

### 5.8 Studija 2: da li se iskazi prenose?

Studija 1 je pokazala da se *recept* prenosi na nove skupove podataka. Studija 2
([docs/STUDY2_TRANSFER.sr.md](docs/STUDY2_TRANSFER.sr.md); protokol preregistrovan i commit-ovan pre nego što je
iskorišćen ijedan test skup cilja) pita da li se prenose *iskazi*: na 52 uparena prenosa između skupova podataka sa
istim promenljivama i istim ciljem (SMD machine-1-1 → 23 druge mašine sa anomalijama u test skupu, Peking Aotizhongxin
→ 11 stanica × 2 zadatka, ETTh1 → ETTh2 i ETTm1 → ETTm2 × 2 zadatka, SKAB valve1 → valve2, valve1 → other, valve2 →
other) iskazi izvora ocenjeni su jednom na test skupu cilja sa zamrznutim (L1) ili na cilju ponovo naučenim (L2)
težinama, prema zadatom receptu naučenom na cilju (L0), najboljoj iz male mreže na razvojnim podelama cilja (L3),
podrazumevanom IBA modelu i linearnom modelu ([sažetak](docs/results/STUDY2_summary.md),
[po cilju](docs/results/STUDY2_transfer.md), [prozori](docs/results/STUDY2_rolling.md); izveštaji su na engleskom).

| | u granici od 10 % od L0 | nije značajno lošije od L0 | tuče podrazumevani IBA model | tuče linearni model | medijana gubitka prema L0 |
|---|---|---|---|---|---|
| L2: preneti iskazi, ponovo naučene težine | 42 od 52 | 44 od 52 | 38 od 52 | 18 od 52 | +0,0 % |
| L1: preneti iskazi i težine | 27 od 52 | 17 od 52 | 27 od 52 | 10 od 52 | +6,6 % |
| L3: konfiguracija podešena na cilju (referenca) | 41 od 51 | – | – | – | +0,0 % |

* **Iskazi se prenose.** Sa novim težinama u granici su od 10 % od sopstvenog recepta cilja na sva 22 prenosa u
  domenu vremena (medijana +0,0 %; za mraz to *jesu* sopstveni iskazi cilja na 7 od 11 stanica), na 17 od 23 serverske
  mašine (bolji od iskaza same mašine na 14; medijana PR-AUC 0,43 prema 0,40) i na zadatku *promene* temperature ulja
  (+1,3 % i +1,1 %, kao što je našao E22), a tuku iskaze naučene na cilju podrazumevanom konfiguracijom na 38 od 52
  prenosa. Ne prenose se tamo gde su iskazi bili svojstveni izvoru: zadatak velikog *rasta* temperature ulja (+32 %),
  kvarovi ventila → drugi kvarovi na SKAB-u (+22 % do +34 %) i 6 serverskih mašina.
* **Težine se ne prenose.** Zamrznute koštaju medijanu od 6,6 %; na zadacima anomalija logističke težine izvora daju
  ekstremne verovatnoće na drugoj mašini (L1 u granici od 10 % na 5 od 23 servera, medijana PR-AUC 0,10 prema 0,40), na
  energetskim zadacima 38–57 %. Na zadacima vremena prenose se i težine (21 od 22 u granici od 10 %), a sa SKAB
  valve1 na valve2 zamrznuti model je bolji od sopstvenog modela cilja (PR-AUC 0,957 prema 0,937).
* **Drugačiji iskazi, ista tačnost.** Preneti iskazi dele malo literala sa sopstvenim iskazima cilja (Jaccard 0,11 na
  serverima, 0,07–0,15 u energetici, 0,64 u domenu vremena), a predviđaju otprilike jednako dobro: na ovim podacima više
  skupova iskaza opisuje cilj podjednako dobro, pa formulu treba čitati kao jedan dobar opis (§5.4).
* **Konfiguracija podešena na cilju malo dobija** u odnosu na zadati recept (medijana +0,0 %; −2,7 % u energetici), a
  na serverima je lošija od recepta na 16 od 23 mašine: kod anomalija su razvojne podele slab vodič za test skup.
* **Drugi skup podataka o usevima ne postoji.** Svaki dostupan kandidat je kopija ili roditelj Kaggle fajla, pa je
  višeklasni par izostavljen; provera je usput pokazala da je crop fajl koji se ovde koristi (kopija sa Hugging Face-a)
  regenerisana izvedenica Kaggle podataka, a ne original ([detalji](docs/STUDY2_TRANSFER.sr.md#2-parovi)).

### 5.9 Podešen model iznad iskaza, ograničena log veza, formule konsenzusa i zajedničke formule (E23–E26)

Četiri dopunska eksperimenta, svaki izabran na razvojnim podelama i pokrenut jednom na test skupu
([EXTENSIONS.md](docs/results/EXTENSIONS.md)). E23 i E24 promenili su potvrđene konfiguracije, pa tabele iznad već
koriste njihova podešavanja; E25 i E26 su opcije, opisane ovde, a nisu usvojene.

| eksperiment | zadaci | test skup |
|---|---|---|
| E23: model iznad iskaza podešen mrežama modela za poređenje | prvih devet, PSM | logistička regresija iznad iskaza: u granici od 0,3 % od C = 1 na svakom zadatku; boosting model iznad iskaza: promena u ETT 1,531 → 1,478, promena u Jeni 1,753 → 1,709, occupancy 0,104 → 0,119 |
| E24: donja granica log veze × temperatura × C | crop, DSADS | DSADS log-gubitak 0,512 → 0,379 (tačnost 88,2 → 88,8 %); crop bez promene (0,128) |
| E25: formule konsenzusa (glasanje na pet delova redova za učenje) | prvih devet, PSM | stabilnost literala preko podela, medijana 0,39 → 0,41 (promena u Jeni 0,13 → 0,30); tačnost u granici od 1 % na sedam od deset zadataka |
| E26: jedan skup formula zajednički za sve oznake | Emotions, Yeast | literala 120 → 18 i 606 → 40; log-gubitak 0,425 → 0,436 i 0,450 → 0,449 |

* **Fiksna kazna nije bila hendikep.** Podešavanje parametra C logističke regresije iznad iskaza (mreža koju je imao
  linearni model nad sirovim promenljivama) pomerilo je rezultat na test skupu najviše za 0,3 % na svakom zadatku: sa
  nekoliko standardizovanih iskaza i hiljadama redova C = 1 jedva regularizuje. Podešavanje boosting modela iznad
  iskaza pomoglo je tamo gde je bio najslabiji (promena u ETT −3,5 %, promena u Jeni −2,5 %), a pogoršalo occupancy
  (+14 %), kao što je podešavanje pogoršalo i neke modele za poređenje. Sa ovim podešavanjima skor čitljivog modela
  (§5.2) je isti, osim što sada na DSADS-u tuče i podrazumevani IBA model i LightGBM.
* **DSADS: kazna pomaže, kalibracija ne.** Temperatura procenjena unutar redova za učenje, sa celim ljudima izdvojenim,
  ispada 1,07: ljudi iz učenja deluju međusobno kalibrisano, a razlikuju se novi ljudi iz test skupa. Pomaže jača
  kazna: razvoj je izabrao C = 0,1 sa temperaturom (0,379 na test skupu); samo C = 0,1 daje 0,352, a donja granica od
  0,01 za svaki iskaz 0,476. Čitljivi model je i dalje iza linearnog modela na neviđenim ljudima (0,263). Na crop i
  Dry Bean ništa se ne menja za više od 3 %.
* **Formule konsenzusa stabilizuju samo ono što je pretraga učinila nestabilnim.** Gde su dva iskaza po grupi i pretraga
  davali različite formule od podele do podele ili od semena do semena, glasanje pomaže (promena u Jeni: 0,13 → 0,30
  preko podela, 0,20 → 0,38 preko semena, uz RMSE 2,33 → 2,37; PSM 0,41 → 0,49); kod konfiguracija bez pretrage, čije
  formule dolaze iz korelacija, stabilnost se pomera za nekoliko stotih. Tačnost na test skupu je u granici od 1 % na
  sedam od deset zadataka, lošija na PSM-u (0,386 → 0,313) i bolja na DSADS-u (0,512 → 0,450). Dostupno kao
  `iba.consensus`.
* **Zajedničke formule čine modele sa više oznaka kratkim.** Jedan skup formula za sve oznake, svaka oznaka sa
  sopstvenim težinama, ima 18–40 literala umesto 120–606, uz log-gubitak u granici od 3 % od posebnog skupa za svaku
  oznaku (bolji na Yeast bez pretrage, 0,449 prema 0,450). Ulazi koje koristi više se menjaju od podele do podele
  (0,80 → 0,34), jer jedan skup mora da služi svim oznakama. Dostupno kao `iba.shared_labels`.
### 5.10 Promene samog metoda: dopunjeni iskazi, atributi sa pragom, kopule (E27–E30)

Tri promene samog metoda, svaka isprobana na razvojnim podelama prvih devet zadataka naspram potvrđene čitljive
konfiguracije, a najbolja kombinacija po zadatku pokrenuta jednom na test skupu
([METHOD_PILOTS.md](docs/results/METHOD_PILOTS.md), [istorija](docs/HISTORY.md#changes-to-the-method-itself-e27e30)).
Potvrđene konfiguracije iznad su nepromenjene; ovo su opcije.

| zadatak | izabrano u razvoju | čitljivi model | sa promenom | promena na test skupu |
|---|---|---|---|---|
| DSADS (log-gubitak) | dopunjeni iskazi | 0,379 | 0,284 | −25,0 % |
| crop (log-gubitak) | dodat "x je iznad t" | 0,128 | 0,111 | −13,3 % |
| promena u Jeni (RMSE) | dopunjeni, preko grupa | 2,328 | 2,135 | −8,3 % |
| occupancy (log-gubitak) | dodat "x je iznad t" | 0,0596 | 0,0553 | −7,1 % |
| promena u ETT (RMSE) | dopunjeni, preko grupa | 1,466 | 1,447 | −1,3 % |
| rast u ETT, mraz u Jeni | dopunjeni iskazi | 0,376, 0,2007 | 0,376, 0,2006 | ±0 |
| SKAB (PR-AUC) | oba | 0,364 | 0,361 | −0,6 % |

* **Dopunjeni iskazi nose ono što jedna konjunkcija po grupi ne može.** Kada je formula izabrana, dodaju se još
  najviše tri iskaza, svaki je kandidat koji je najjače povezan sa onim što formula ne objašnjava, i ostaje samo ako
  popravi rezultat na unutrašnjim podelama bar za 0,5 %. Iskaz preko grupa (na promeni u ETT "LUFL__z24 high AND OT
  NOT high": korisno opterećenje niskog napona visoko u odnosu na poslednja 24 sata, dok ulje nije toplo) izražava
  interakciju koju linearni model nad jednim iskazom po grupi ne može da izrazi. Dopunjavanje je pomoglo na pet od
  devet zadataka u razvoju; od pet zadataka za koje je izabrano, na test skupu je popravilo tri, do 25 % (DSADS), a
  dva ostavilo nepromenjena, uz nekoliko literala više. Sa njim čitljivi IBA model pobeđuje lasso i na promeni u Jeni
  i na DSADS (na četiri od ovih devet zadataka umesto na dva), a na DSADS i EBM sa podrazumevanim podešavanjima
  biblioteke interpret.
* **"x je iznad t" pomaže tamo gde je prag bitan.** Blagi prag na tački preseka koju bi izabralo stablo dubine jedan,
  pored "x je visoko", smanjio je log-gubitak na test skupu za 13 % na crop i za 7 % na occupancy; umesto "x je
  visoko" pogoršao je sedam od devet zadataka u razvoju. Tačke preseka se pomeraju od podele do podele, pa su literali
  manje stabilni.
* **Kopula se lepo čita, a ne predviđa bolje.** Sa atributima ranga kopula kao generalizovani proizvod čini da je "x je
  visoko I y je visoko" udeo redova za učenje koji su ispod datog reda po oba atributa. Gumbelova kopula po iskazu
  ostala je u granici od 2 % od proizvoda na sedam zadataka, a na dva je bila lošija; empirijska kopula bila je lošija
  na osam. Dostupna je, ali se ne preporučuje radi tačnosti.
* **Izbor mnogo iskaza lasso putanjom nije uspeo.** Do deset iskaza sa lasso putanje preko kandidata (recept metoda
  RuleFit, sa IBA iskazima kao pravilima) bilo je lošije na osam od devet zadataka: na vremenski uređenim unutrašnjim
  podelama izbor tačke na putanji je nestabilan.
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
ibalab sources                                   # priloženi skupovi podataka
ibalab run configs/studies/occupancy.yaml        # metrike i formule po podeli
ibalab run configs/studies/occupancy.yaml --stage confirmation
```

### Aplikacija

```bash
streamlit run app/streamlit_app.py
```

Aplikacija gradi model korak po korak (podaci i zadatak, grupe, transformacije, atributi i formule, model i
evaluacija), objašnjava svaku opciju iza dugmeta ℹ️, a ceo metod na kartici *Vodič*, i radi na srpskom i engleskom
(izbor na vrhu bočnog menija). Iskaz svake grupe prikazuje kao rečenicu, kao logičku funkciju i kao njen GBP,
objašnjava pojedinačna predviđanja, poredi konfiguraciju sa drugim modelima i izvozi je kao YAML.
[docs/DEMO.sr.md](docs/DEMO.sr.md) prolazi kroz nju na vašem CSV fajlu.

### Formule jezičkog modela (opciono)

```bash
pip install -e ".[llm]"
echo "ANTHROPIC_API_KEY=..." > .env            # nikad se ne komituje
ibalab elicit --source jena --kind binary --out priors/jena_frost.yaml
```

Model dobija samo naziv skupa podataka, cilj i opis svake promenljive, nikad vrednosti. Odgovor se čuva sa hešom upita
i brojem utrošenih tokena, a `iba.init: llm` kreće od njega; eksperimenti čitaju sačuvane fajlove i nikad ne pozivaju
API.

### Testovi

```bash
pip install -e ".[dev,baselines]"
ruff check . && pytest -q
```

## 7. Repozitorijum

| putanja | sadržaj |
|---|---|
| [`src/ibalab/`](src/ibalab) | biblioteka: `algebra.py` (atributi, GBP), `formula.py`, `search.py` (ABC, PSO, DE), `grouping.py`, `features.py` (transformacije), `embeddings.py`, `estimators.py`, `evaluation.py` (podele, metrike, testovi), `pipeline.py`, `experiments.py`, `data/sources.py` |
| [`app/`](app) | Streamlit aplikacija i njeni tekstovi na engleskom i srpskom |
| [`experiments/`](experiments) | specifikacije eksperimenata |
| [`docs/results/`](docs/results) | izveštaj svakog eksperimenta, [poređenja jedan na jedan](docs/results/HEAD_TO_HEAD.md), [E23–E26](docs/results/EXTENSIONS.md), [E27–E30](docs/results/METHOD_PILOTS.md) |
| [`docs/HISTORY.md`](docs/HISTORY.md) | kako je metod razvijan (E0–E30, Studija 2; na engleskom) |
| [`docs/STUDY2_TRANSFER.sr.md`](docs/STUDY2_TRANSFER.sr.md) | Studija 2: da li se iskazi prenose? Preregistracija, protokol i rezultati na uparenim skupovima ([EN](docs/STUDY2_TRANSFER.md)) |
| [`docs/DESIGN.md`](docs/DESIGN.md) | softverski dizajn |
| [`docs/DEMO.sr.md`](docs/DEMO.sr.md) | aplikacija na vašem CSV fajlu, korak po korak |
| [`docs/PREDICTION_WALKTHROUGH.sr.md`](docs/PREDICTION_WALKTHROUGH.sr.md) | jedno predviđanje izračunato ručno, od sirovih ulaza do prijavljenog rezultata |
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
- J. Kennedy, R. Eberhart, *Particle swarm optimization*, Proceedings of ICNN'95, 1942–1948, 1995.
- R. Storn, K. Price, *Differential evolution – a simple and efficient heuristic for global optimization over
  continuous spaces*, Journal of Global Optimization 11, 341–359, 1997.
- Ovaj paket uopštava metod iz [iba-interpretable](https://github.com/aleksa-r/iba-interpretable), koji je IBA formule
  primenio na finansijsko predviđanje.

## Licenca

Apache-2.0. Skupovi podataka zadržavaju svoje licence (§3.1).
