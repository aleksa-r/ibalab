# Studija 2: Da li se iskazi prenose?

Studija 1 ([README §5](../README.sr.md#5-rezultati)) pokazala je da se *recept* prenosi na nove skupove podataka: jedna
IBA konfiguracija zadata unapred daje čitljiv model koji je na većini drugih skupova podataka ravan linearnom modelu.
Samo jedan od tih skupova delio je promenljive sa svojim prvim skupom, pa su se *sami iskazi* mogli isprobati na drugom
skupu samo jednom (E22, ETTh1 → ETTh2). Studija 2 postavlja to pitanje kako treba, na uparenim skupovima: dva skupa
podataka sa istim promenljivama i istim ciljem, gde se iskazi naučeni na prvom (*izvoru*) mogu bez izmena primeniti na
drugi (*cilj*).

Pitanje ima tri nivoa. Da li iskazi predviđaju na cilju kada se **ništa** ne uči ponovo osim skaliranja atributa (L1)?
Kada se težine uče ponovo, a iskazi ostaju (L2)? I koliko se gubi u odnosu na model naučen na cilju (L0), na najbolju
od male mreže konfiguracija na cilju (L3), na podrazumevani IBA model i na linearni model?

**Preregistracija.** Sve do [§8](#8-rezultati) napisano je i urađen je commit pre nego što je iskorišćen ijedan test
skup cilja (podaci su učitani samo da se proveri šema i prebroje redovi i događaji, [§2](#2-parovi)). Odstupanja od
protokola, ako ih ima, navedena su u [§7](#7-odstupanja). Rezultati su upisani ispod crte u §8. Engleska verzija
dokumenta: [STUDY2_TRANSFER.md](STUDY2_TRANSFER.md); ona je merodavna za brojeve.

## 1. Izvori, ciljevi i šta se prenosi

**Par** čine izvorni i ciljni skup podataka sa istim promenljivama (imena, značenje, jedinice) i istom definicijom
cilja; videti tabelu parova ([STUDY2_pairs.md](results/STUDY2_pairs.md), koju iz podataka piše
[`scripts/transfer_pairs.py`](../scripts/transfer_pairs.py)). **Izvorni model** je zadati recept Studije 1 naučen na
razvojnim redovima izvora, tačno onako kako ga uči potvrda (spec
[`T0_transfer_sources.yaml`](../experiments/T0_transfer_sources.yaml)): min-max atributi, najviše √n literala po iskazu,
transformacije izabrane automatski iz zadatog skupa na unutrašnjim podelama, ekspertske grupe (SMD, čijih je 38 metrika
jedan neimenovani blok, koristi grupe dobijene klasterovanjem promenljivih), početna formula iz korelacija na učenju,
pretraga pčelinjom kolonijom sa budžetom od 400 ocena, jedno seme (0). Iz zapisa njegove poslednje podele na cilj se
prenose tri stvari:

* **iskazi** (`formula_dict`: po grupi, potvrđeni i negirani literali),
* **grupe** (koje promenljive svaki iskaz sme da koristi),
* **težine i slobodni član** linearnog modela nad vrednostima iskaza (`linear_model`, zapisani na sirovoj skali, pa je
  standardizacija iskaza već uračunata).

E22 je preneo *podešene* iskaze ETTh1 (E12). Studija 2 za svaki par prenosi iskaze zadatog recepta, da bi svi izvori
bili tretirani jednako; par ETTh1 → ETTh2 ponovljen je po ovom protokolu.

## 2. Parovi

| grupa | izvor → ciljevi | zadaci | cilj-zadataka | razvojni / test redovi cilja | licenca |
|---|---|---|---|---|---|
| serveri (T1) | SMD machine-1-1 → ostalih 27 mašina; *bliske* = machine-1-2 … 1-8 (7), *daleke* = 2-x i 3-x (20) | anomalije (PR-AUC) | 27 | 20.133–24.431 / 3.554–4.312 | MIT |
| vreme (T2) | Peking, Aotizhongxin → ostalih 11 stanica | promena temperature za 6 h (RMSE); mraz u 24 h (log-gubitak) | 22 | 29.760 / 5.256 | CC BY 4.0 |
| energetika (T3) | ETTh1 → ETTh2 (satno); ETTm1 → ETTm2 (15 min) | promena temperature ulja za 6 h (RMSE); veliki rast, gornjih 20 % (log-gubitak) | 4 | ETTh2 14.795 / 2.613; ETTm2 59.183 / 10.449 | CC BY-ND 4.0 |
| industrija (T4) | SKAB valve1 → valve2; valve1 → other; valve2 → other | anomalije (PR-AUC) | 3 | valve2 710 / 212; other 2.783 / 404 | GPL-3.0 |

Ukupno 56 cilj-zadataka. Izvori: SMD iz repozitorijuma OmniAnomaly (GitHub raw), kvalitet vazduha Pekinga sa UCI
(skup 501), ETDataset sa GitHub raw, SKAB sa GitHub raw; učitavači su u
[`src/ibalab/data/sources.py`](../src/ibalab/data/sources.py) (`smd(machine)`, `beijing(site)`, `ett(station)`,
`ettm(station)`, `skab(subset)`), testovi u [`tests/test_sources.py`](../tests/test_sources.py).

**Poklapanje šeme.** Svaki cilj ima iste kolone kao njegov izvor. Na SMD-u metrika koja je na nekoj mašini konstantna
izostavlja se iz promenljivih te mašine, pa većini ciljeva nedostaje jedna ili dve od 32 žive metrike mašine 1-1 (m26 i
m28 kod većine; mašini 3-5 još m34 i m35, mašini 3-10 još m31, mašini 3-11 m12 i m24); preneti literal nad takvom
metrikom na cilju se izostavlja ([§3](#3-protokol)). Pekinške stanice imaju istih 17 promenljivih i 6 grupa; ETTh2 i
ETTm2 istih 11 promenljivih i 5 grupa kao ETTh1 i ETTm1; podskupovi SKAB-a istih 8 promenljivih i 4 grupe. Podskupovi
SKAB-a su fajlovi eksperimenata sa probnog stola: valve1 = 16 eksperimenata sa postepenim zatvaranjem izlaznog ventila,
valve2 = 4 sa ulaznim ventilom, other = 14 sa debalansom rotora, kavitacijom i sličnim; test skup podskupa čine njegovi
poslednji eksperimenti (blokovi), nikad redovi eksperimenta viđenog na učenju.

**Petnaestominutni podaci.** ETTm1 i ETTm2 imaju iste promenljive kao satni transformatori, u koracima od 15 minuta.
Da bi preneti iskaz značio isto, klizni prozori i kašnjenja zadati su u koracima od jednog dana i jednog sata
(`transforms: {windows: [96], lags: [4]}`): *"u odnosu na poslednja 24 sata"* i *"pre sat vremena"* na oba.

**Test skupovi anomalija.** PR-AUC traži anomalne redove u test skupu. Četiri SMD cilja ih nemaju (machine-1-7, 2-8,
3-4, 3-5): njihov PR-AUC nije definisan i **unapred su isključeni iz poređenja po PR-AUC** (upareni testovi po
log-gubitku ipak se prijavljuju). Još pet ima manje od deset anomalnih test redova (machine-1-8: 3, 2-3: 5, 2-9: 7,
3-7: 7, 3-2: 9); oni ostaju u poređenju, uz oznaku, jer je PR-AUC na tako malo redova nestabilan. Test skup SKAB valve2
ima jedan anomalni događaj (84 reda), other dva (121 red).

**Poljoprivreda: nema pravog para, izostavljeno.** Zadatku crop treba drugi skup sa N, P, K, temperaturom, vlažnošću,
pH i padavinama i preklapajućim oznakama useva. Svaki dostupan fajl sa tih sedam promenljivih i 22 useva je kopija
jednog Kaggle skupa (A. Ingle; kopije na Hugging Face-u: `jason1966/aksahaha_crop-recommendation`,
`Samarth-27/Crop-Recommendation-Parameters`, `Solshine/CollegeOfAgricultureAndForestry_Agricultural_Crop_Dataset`, sve
sa istih 2.200 redova celobrojnih N, P, K koji počinju istim redom za pirinač, ili njihov podskup). Jedini fajl sa više
useva, `MuraliKrish/cropData` (cpdata.csv: 3.100 redova, 31 usev), ima samo temperaturu, vlažnost, pH i padavine i
**sadrži svih 2.200 redova Kaggle fajla** (tačno poklapanje četiri zajedničke promenljive na 4 decimale;
[STUDY2_crop_check.md](results/STUDY2_crop_check.md), piše ga
[`scripts/crop_pair_check.py`](../scripts/crop_pair_check.py)): to je roditelj istih podataka, ne drugi skup. Ni
objavljene alternative nisu parovi: Afzal i dr. 2025 (Sci. Rep.) koriste istih 2.200 redova; bangladeški skup SPAS
(Mendeley, 10.17632/cphdw4z5kw.2) nema hranljive materije zemljišta ni pH; etiopski skup (Mendeley,
10.17632/8v757rr4st.1) ima druge promenljive i samo žitarice; skup na IEEE DataPort-u (10.21227/3ays-5h79) traži
prijavu. Par je izostavljen, umesto da se radi na kopiji. (Provera je usput pokazala da fajl koji je Studija 1
koristila, kopija `randalakab/Crop-recommendation`, **nema nijedan zajednički red** sa Kaggle fajlom i ima necelobrojne
N, P, K: to je regenerisana izvedenica Kaggle podataka sa ista 22 useva i 100 redova po usevu, ali drugačijim
vrednostima po usevu. Rezultati Studije 1 na crop zadatku važe za taj fajl; to bi trebalo da piše u README-u.)

Pošto je jedini višeklasni par izostavljen, pravilo po klasama ispod ([§5](#5-pravila-odlučivanja)) navedeno je radi
zapisa i ne primenjuje se.

## 3. Protokol

Po cilj-zadatku šest konfiguracija, svaka ocenjena **jednom** na test skupu cilja:

| konfiguracija | iskazi | grupe | težine | skaliranje atributa | transformacije | uloga |
|---|---|---|---|---|---|---|
| `L0_recipe` | nađeni na cilju (zadati recept) | cilja | naučene na cilju | naučeno na cilju | izabrane na unutrašnjim podelama cilja | referenca: recept na cilju |
| `L1_frozen` | **izvora, zamrznuti** | izvora | **izvora, zamrznute** | naučeno na cilju | one iz iskaza izvora | iskazi i težine putuju kakvi jesu |
| `L2_refit` | **izvora, zamrznuti** | izvora | ponovo naučene na cilju | naučeno na cilju | one iz iskaza izvora | iskazi putuju, težine se uče (ono što je radio E22) |
| `L3_tuned` | nađeni na cilju (najbolja iz mreže) | cilja | naučene na cilju | naučeno na cilju | zadate ili izabrane, po mreži | gornja referenca: cilj podešen |
| `default_iba` | nađeni na cilju (podrazumevane vrednosti) | cilja | naučene na cilju | naučeno na cilju | zadati skup skupa podataka | kao u Studiji 1 |
| `raw_linear` | – | – | naučene na cilju | standardizovano | zadati skup skupa podataka | kao u Studiji 1 |

*Naučeno na cilju* znači na razvojnim redovima cilja (faza potvrde) ili na redovima pre svakog prozora (uzastopni
prozori); test skup se nikad ne koristi ni za učenje ni za izbor.

**L1, zamrznuti iskazi i težine.** `iba.init: manual` sa `formula_dict` izvora, `groups.mode: manual` sa grupama izvora,
`iba.search: none`, `iba.scaler: minmax` i nova opcija `iba.weights: manual` sa `linear_model` izvora (težina po iskazu,
slobodni član; [`src/ibalab/config.py`](../src/ibalab/config.py), [`estimators.py`](../src/ibalab/estimators.py),
[`pipeline.py`](../src/ibalab/pipeline.py); jedinični testovi u [`tests/test_transfer.py`](../tests/test_transfer.py)
proveravaju da zamrznute težine tačno reprodukuju predikcije naučenog modela i da ne gledaju oznake na učenju). Uče se
samo min-max opsezi atributa, na redovima za učenje cilja. Transformacije su one koje iskazi izvora koriste, plus
sirove promenljive. Literal čija promenljiva na cilju ne postoji izostavlja se iz iskaza; iskaz koji izgubi sve literale
nestaje, a njegova težina ostaje neiskorišćena (oboje se zapisuje). Kod anomalija i binarnih zadataka zamrznuti model su
težine logističkog modela nad vrednostima iskaza, pa su njegove verovatnoće kalibracija izvora na redovima cilja.

**L2, zamrznuti iskazi, ponovo naučene težine.** Isto, sa `iba.weights: fit`: RidgeCV (regresija) ili logistička
regresija (C = 1) nad vrednostima iskaza, kao u Studiji 1.

**L3, podešeno na cilju.** Mreža od 2 × 2 × 2 = 8 konfiguracija na razvojnim podelama cilja (specovi
[`T1_servers_grid.yaml`](../experiments/T1_servers_grid.yaml) … [`T4_industrial_grid.yaml`](../experiments/T4_industrial_grid.yaml)):
rang ili min-max atributi × dva ili √n literala × zadate transformacije skupa podataka ili automatski izbor.
Konfiguracija sa najboljom srednjom primarnom metrikom preko četiri razvojne podele (nerešeno: prva u izveštaju mreže,
abecedno) pokreće se jednom na test skupu kao `L3_tuned`. To je jedina konfiguracija u studiji izabrana na podacima
cilja; gornja je referenca, ne takmac.

**Semena.** Jedno seme (0) za pretragu formula, kao u pokretanjima zadatog recepta u Studiji 1 (E15). Studija 1 je
našla da seme pretrage malo pomera primarnu metriku (E14); studija semena ovde nije u planu.

## 4. Podele, metrike i testovi

* **Podele** kao u Studiji 1: test skup je poslednjih 15 % vremenske serije (SMD, Peking, ETT) ili poslednji
  eksperimenti podskupova SKAB-a; pre njega četiri razvojne podele sa rastućim prozorom (SKAB: po blokovima
  eksperimenata). Mreža za L3 bira se na razvojnim podelama; sve se ocenjuje na test skupu jednom
  (`evaluation.stage: confirmation`).
* **Uzastopni prozori** (`evaluation.stage: rolling`, `windows: 3`): test skup isečen na tri uzastopna prozora, svaki se
  uči na svemu pre njega, za svih šest konfiguracija na svakom cilj-zadatku. Prozor zadatka anomalija bez anomalnih
  redova nema PR-AUC i izostavlja se iz brojanja prozora.
* **Primarne metrike**: RMSE (regresija), log-gubitak (binarni), PR-AUC (anomalije). Sporedne metrike ostaju kako ih
  pokretač beleži (MAE, R², skill; Brier, ROC-AUC, F1, MCC).
* **Upareni testovi** na istim test redovima prema `L0_recipe`, kao u Studiji 1 (`ibalab.experiments.paired`): gubitak
  po redu = kvadratna greška (regresija) ili log-gubitak (binarni i anomalije; PR-AUC nema oblik po redu), interval
  poverenja od 95 % bootstrap-om pomičnih blokova za srednju razliku gubitka (blok 24) i Diebold–Marianov test sa HAC
  varijansom. Konfiguracija je *značajno lošija* od L0 kada joj interval leži iznad nule.
* **Preklapanje iskaza** između prenetih iskaza (kakvi su na cilju, posle izostavljanja nedostupnih literala) i
  sopstvenih L0 iskaza cilja (poslednja podela): **Jaccard literala**, gde je literal (promenljiva, transformacija,
  polaritet) i dva skupa se porede bez obzira na grupu; **Jaccard iskaza**, gde je iskaz njegova grupa sa skupom
  literala i dva iskaza su jednaka samo ako su im skupovi jednaki. Oba su u [0, 1]; 1 = isti iskazi.

## 5. Pravila odlučivanja

Zadata pre pokretanja. **X = 10 %.**

* Konfiguracija se **prenosi** na cilj-zadatku kada joj je primarna metrika u granici od 10 % od L0: za RMSE i
  log-gubitak (metrika − L0) / L0 ≤ 0,10, za PR-AUC (L0 − metrika) / L0 ≤ 0,10. Prijavljuje se po nivou: *iskazi se
  prenose* (L2 u granici od 10 %), *iskazi i težine se prenose* (L1 u granici od 10 %), kao **k od n** cilj-zadataka po
  grupi i ukupno, gde n za PR-AUC isključuje četiri SMD cilja bez anomalnih test redova.
* Pored toga strože čitanje: konfiguracija **nije značajno lošija** od L0 (interval od 95 % razlike gubitka sadrži nulu
  ili leži ispod nje).
* **Prema modelima naučenim na cilju**: na koliko cilj-zadataka L1 i L2 tuku `default_iba` (iskaze naučene na cilju
  podrazumevanom konfiguracijom) i `raw_linear` (linearni model nad svim sirovim promenljivama cilja). Preneti iskazi
  koji tuku podrazumevani model vrede više od učenja podrazumevanih iskaza na licu mesta.
* **Gubitak po nivou**: medijana i raspon relativne razlike prema L0 za L1, L2, L3, podrazumevani i linearni, po grupi.
  L3 kaže koliko bi konfiguracija podešena na cilju dobila u odnosu na zadati recept.
* **Bliski i daleki serveri**: relativne razlike L1 i L2 za sedam ciljeva machine-1-x prema dvadeset ciljeva 2-x/3-x,
  sa Mann–Whitneyjevim U testom (opisno; 7 prema 20 ima malu moć).
* **Uzastopni prozori**: broj od tri prozora u kojima su L1 i L2 u granici od 10 % od L0, sabran po grupi.
* **Više klasa (radi zapisa, ne primenjuje se)**: formule po klasi; klasa se prenosi kada je L2 log-gubitak po klasi u
  granici od 10 % od L0; prijavljuje se kao k od n klasa.

## 6. Specovi, brojevi i redosled pokretanja

| korak | spec | faza | studije | šta koristi |
|---|---|---|---|---|
| 1 | `T0_transfer_sources` | potvrda | 27 (9 izvora × recept, podrazumevani, linearni) | razvojne redove i test skupove izvora; daje prenete iskaze |
| 2 | `T1_servers_grid`, `T2_weather_grid`, `T3_energy_grid`, `T4_industrial_grid` | razvoj | 216, 176, 32, 16 (8 po cilj-zadatku) | samo razvojne podele ciljeva |
| 3 | `T1_servers_confirmation` … `T4_industrial_confirmation` | potvrda | 162, 132, 24, 14 (= 332) | test skupove ciljeva, jednom |
| 4 | `T1_servers_rolling` … `T4_industrial_rolling` | uzastopni prozori | 332 | test skupove ciljeva u tri prozora |

Specove ciljeva piše [`scripts/make_transfer.py`](../scripts/make_transfer.py) iz zapisa T0 i izveštaja mreže (faza
`targets`), pa postoje tek posle koraka 1 i 2; generator i prvi specovi commit-ovani su zajedno sa ovim protokolom.
Izveštaji: `python -m ibalab.experiments report` po specu (tabele i upareni testovi u `docs/results/`), zatim
[`scripts/transfer_report.py`](../scripts/transfer_report.py) za tabelu po cilju, brojanja k od n, mere preklapanja i
brojanja prozora (`docs/results/STUDY2_*.md`).

## 7. Odstupanja

Zapisana posle pokretanja; nijedno ne menja pravilo odlučivanja ni značenje nekog broja.

* Specovi ciljeva čuvaju konfiguraciju mreže izabranu za L3 u napomeni na nivou speca (`l3_from_grid`), a ne kao
  ključ u svakom unosu skupa podataka, što učitavač konfiguracije odbija. Konfiguracije su nepromenjene.
* Sažetak i upareni testovi pokretača prilagođeni su test skupu bez ijednog događaja (PR-AUC tada ne postoji); zapisi
  su dobili polje `unused_weights` (iskazi izvora koje je cilj izgubio). Brojevi nisu pogođeni.
* **Jaccard iskaza** poredi iskaze kao skupove literala, bez imena grupe: grupe SMD-a nastaju klasterovanjem, pa grupe
  izvora i cilja nose različita imena i kada im se iskazi poklapaju. Za skupove sa ekspertskim grupama oba čitanja su
  ista.
* **k od n** broji prenose (izvor → cilj-zadatak); SKAB *other* ima dva izvora, pa industrijska grupa ima 3 prenosa na
  2 cilja, a kolone L3, podrazumevani i linearni su po cilju. n = 52 prenosa (51 cilj) posle preregistrovanog
  isključenja četiri SMD cilja bez anomalnog test reda.
* **Uzastopni prozori** se na SKAB-u seku po eksperimentima, pa test skup valve2 (jedan eksperiment) daje jedan
  prozor, a *other* dva; ostali ciljevi imaju tri.

---

## 8. Rezultati

Izveštaji (na engleskom): [STUDY2_summary.md](results/STUDY2_summary.md) (brojanja i medijane ispod),
[STUDY2_transfer.md](results/STUDY2_transfer.md) (svaka konfiguracija na svakom cilju, upareni testovi, preklapanje
iskaza), [STUDY2_rolling.md](results/STUDY2_rolling.md) (prozori test skupa), [izveštaj T0](results/T0_transfer_sources_confirmation.md)
o izvorima, izveštaji mreže (`T1_servers_grid_development.md` …) i izveštaji pokretača po specu
(`T1_servers_confirmation_confirmation.md` …) u `docs/results/`. Sve piše [`scripts/transfer_report.py`](../scripts/transfer_report.py)
i `python -m ibalab.experiments report` iz `results/`.

### 8.1 Ukratko

**Iskazi se prenose; težine uglavnom ne.** Sa iskazima izvora i ponovo naučenim težinama (L2) 42 od 52 prenosa su u
granici od 10 % od sopstvenog recepta cilja (L0), a 44 nisu značajno lošija. Sa zamrznutim težinama (L1) u granici od
10 % je 27 od 52, a 17 nije značajno lošije. Preneti iskazi tuku podrazumevani IBA model naučen na cilju na 38 od 52
prenosa (L2), a linearni model nad svim promenljivama cilja na 18. Preko prozora test skupa slika je ista: L2 u
granici od 10 % od L0 u 85 od 114 prozora, L1 u 67.

| grupa | n (ciljeva) | L1 u 10 % | L2 u 10 % | L3 u 10 % | L1 nije znač. lošije | L2 nije znač. lošije | L2 tuče podrazumevani | L2 tuče linearni | L1 prozori | L2 prozori |
|---|---|---|---|---|---|---|---|---|---|---|
| serveri | 23 (23) | 5 | 17 | 13 | 3 | 21 | 17 | 14 | 13/42 | 24/42 |
| vreme | 22 (22) | 21 | 22 | 22 | 14 | 20 | 19 | 3 | 53/55 | 54/55 |
| energetika | 4 (4) | 0 | 2 | 4 | 0 | 0 | 2 | 0 | 0/12 | 6/12 |
| industrija | 3 (2) | 1 | 1 | 2 | 0 | 3 | 0 | 1 | 1/5 | 1/5 |
| **sve** | **52 (51)** | **27** | **42** | **41** | **17** | **44** | **38** | **18** | **67/114** | **85/114** |

*n* broji prenose sa definisanom primarnom metrikom; četiri SMD cilja bez anomalnog test reda isključena su, kako je
preregistrovano. *Prozori* = prozori test skupa u kojima je nivo u granici od 10 % od L0 u tom prozoru, od prozora sa
definisanom metrikom.

**Gubitak po nivou**, kao medijana preko prenosa koliko je lošije od L0 (u % od L0; negativno = bolje):

| grupa | L1 zamrznuto | L2 ponovo naučeno | L3 podešeno | podrazumevani IBA | linearni |
|---|---|---|---|---|---|
| serveri (PR-AUC) | +59,6 | −3,5 | +0,5 | +55,5 | +10,5 |
| vreme (RMSE, log-gubitak) | +1,4 | +0,0 | −1,6 | +2,0 | −10,9 |
| energetika (RMSE, log-gubitak) | +47,1 | +16,5 | −2,7 | +3,7 | −3,3 |
| industrija (PR-AUC) | +34,1 | +22,0 | +0,9 | +2,3 | −9,6 |
| sve | +6,6 | +0,0 | +0,0 | +2,2 | −5,7 |

Dakle, iskazi nose ono što recept nauči: na cilju su iskazi izvora sa novim težinama jednako dobri kao iskazi naučeni
tamo (medijana +0,0 %) i bolji od sopstvenih iskaza podrazumevanog modela (+2,2 %). Težine su ono što ne putuje:
zamrznute koštaju medijanu od 6,6 %, a na zadacima anomalija i veći deo rangiranja. Konfiguracija podešena na cilju
(L3) malo dobija u odnosu na zadati recept, osim na energetskim zadacima (−2,7 %), a na serverima je u granici od 10 %
od L0 na samo 13 od 23 cilja: kod anomalija su razvojne podele slab vodič za test skup, kao što je Studija 1 našla na
PSM-u.

### 8.2 Po grupama

**Vreme (Peking, 11 stanica × 2 zadatka).** Iskazi se prenose svuda. Za promenu temperature za 6 sati L2 je u granici
od 0,4 % od L0 na svih 11 stanica (RMSE 2,62–3,03 prema 2,62–3,04), a L1, sa zamrznutim težinama Aotizhongxina, u
granici od 5,8 % na svih 11 (medijana +2,5 %; značajno lošiji na 7, bolji na Huairou). Za mraz L2 je jednak L0 na 7 od
11 stanica, jer preneti iskazi *jesu* sopstveni iskazi cilja (Jaccard 1,00: *"temperatura NIJE visoka I tačka rose NIJE
visoka"*, *"kosinus sezone je visok"* i ostali ispadnu isti na tim stanicama); L1 je bolji od L0 na 6 stanica
(Changping i Dingling −24 % i −26 %, značajno) i pada na Huairou (+117 %), gde težine Aotizhongxina ne odgovaraju (L2,
isti iskazi sa ponovo naučenim težinama, tamo je u granici od 1,1 %). Iskazi za promenu dele 7 od 9 literala sa
sopstvenim iskazima cilja (Jaccard 0,64; 1,00 na Guanyuanu i Wanshouxigongu). Linearni model nad svih 17 promenljivih
bolji je 9–14 % od svake IBA konfiguracije za zadatak promene (kao u Studiji 1), a ravan za mraz.

**Energetika (ETTh1 → ETTh2, ETTm1 → ETTm2).** Iskazi za promenu se prenose, iskazi za rast ne. Za promenu temperature
ulja za 6 sati L2 dostiže RMSE 4,076 na ETTh2 (L0 4,023, +1,3 %) i 4,085 na ETTm2 (L0 4,040, +1,1 %): u granici od 10 %,
iako značajno lošije po uparenom testu (interval [+0,03, +0,82], p = 0,03), i između podrazumevanog modela (4,094,
4,095) i sopstvenog recepta cilja, kao što je E22 našao sa podešenim iskazima (4,076). Za veliki rast L2 je 32 % lošiji
(0,305 prema 0,230 na oba), lošiji i od podrazumevanog modela (0,243): iskazi za rast naučeni na transformatoru 1
(*"visokonaponsko beskorisno opterećenje je visoko u odnosu na poslednja 24 sata I promena korisnog opterećenja NIJE
visoka"*, *"sinus sata je visok I njegov kosinus NIJE visok"*) ne opisuju transformator 2, čiji se sopstveni recept
oslanja na *"sinus sata, pre sat vremena, je visok"* i na jednosatne promene opterećenja; jedini zajednički iskaz,
*"temperatura ulja NIJE visoka u odnosu na poslednja 24 sata"*, nosi suprotne predznake. Za zadatak promene, naprotiv,
dva najjača iskaza su ista na oba transformatora (temperatura ulja i kalendarski iskaz, kao što je našao E22), a
iskazi o opterećenju koji se razlikuju malo znače. Zamrznute težine dodaju još 25–40 poena (L1: +39 % i +38 % za
promenu, +57 % i +55 % za rast; RMSE 5,60). Petnaestominutni par ponavlja satni gotovo broj za broj, a iskazi izvora
su isti na obe rezolucije (sa `z96` i `diff4` umesto `z24` i `diff1`). Preneti iskazi dele samo 1–2 od 7 literala sa
sopstvenim iskazima cilja (Jaccard 0,07–0,15), a za zadatak promene predviđaju gotovo jednako dobro: drugačiji iskazi,
ista tačnost. L3 je jedina konfiguracija koja ovde tuče zadati recept, na tri od četiri zadatka (−2,0 % do −5,4 %,
značajno; dva literala po iskazu umesto √n); za rast na ETTh2 mreža je izabrala sam recept.

**Serveri (SMD machine-1-1 → 27 mašina).** Sa ponovo naučenim težinama iskazi mašine 1-1 su bar jednako dobri kao
iskazi naučeni na cilju: L2 je u granici od 10 % od L0 na 17 od 23 mašine koje se mogu oceniti, a *bolji* na 14
(medijana PR-AUC 0,430 prema 0,403; značajno bolji po log-gubitku na 6, lošiji na 2), tuče podrazumevani IBA model na 17
i linearni model na 14. Zamrznute težine padaju: L1 je u granici od 10 % na 5 mašina (medijana PR-AUC 0,101) i značajno
lošiji po log-gubitku na 20 od 23; logističke težine mašine 1-1, naučene na iskazima koji su tamo gotovo konstantni,
ogromne su (do 3.642 na sirovoj skali) i verovatnoće na drugoj mašini su ekstremne. Preneti iskazi gotovo ništa ne dele
sa sopstvenim iskazima cilja (Jaccard literala 0,11, medijana; iskaza 0,05): klasterovane grupe mašina i iskazi koje
recept nalazi razlikuju se od mašine do mašine, a ipak iskazi mašine 1-1 rangiraju anomalije drugih mašina jednako
dobro kao njihovi. Bliske i daleke mašine se ne razlikuju (L2 medijana −0,4 % na machine-1-x prema −8,7 % na 2-x/3-x,
Mann–Whitney p = 0,47; L1 +74 % prema +46 %, p = 0,20). Brojevi su nestabilni: pet od 23 mašine koje se mogu oceniti
ima manje od deset anomalnih test redova, a relativne razlike tamo idu u hiljade procenata (machine-3-7: L0 0,001, L2
0,430); brojanja prozora (L2 u granici od 10 % u 24 od 42 prozora, L1 u 13) i medijane su bolji sažetak. L3, izabran
na razvojnim podelama svake mašine, u granici je od 10 % od L0 na 13 mašina, a lošiji od L0 na 16.

**Industrija (SKAB).** Sa valve1 na valve2 prenose se i iskazi i težine: L1 PR-AUC 0,957 prema L0 0,937 (bolje; upareni
test po log-gubitku kaže značajno lošije, jer zamrznuta kalibracija ne odgovara), L2 0,922 (+1,6 %). Na *ostale*
eksperimente (debalans rotora, kavitacija …) ne prenosi se ništa: L1 0,21 i L2 0,24–0,25 prema L0 0,32 (+22 % do
+34 %), iz oba podskupa sa ventilima. Tamo linearni model nad osam sirovih promenljivih (0,39) tuče svaku IBA
konfiguraciju, a i sam L0 je slab; iskazi o ventilima (*"protok NIJE visok"*, težina +6,9) opisuju ventil koji se
zatvara, a ne rotor u debalansu. Iskazi valve1 i valve2 dele 3 od 5–7 literala (Jaccard 0,33).

### 8.3 Šta se gubi, nivo po nivo

| nivo | šta putuje | medijana gubitka | gde pada |
|---|---|---|---|
| L2: iskazi | iskazi i grupe; težine ponovo naučene | +0,0 % (u granici od 10 % na 42 od 52) | energetski zadatak *rasta* (+32 %), SKAB ventil → other (+22–26 %), 6 serverskih mašina |
| L1: iskazi i težine | sve osim skaliranja atributa | +6,6 % (u granici od 10 % na 27 od 52) | zadaci anomalija (zamrznute logističke težine: medijana PR-AUC 0,10 prema 0,40 na serverima), energetika (+38–57 %), jedna stanica za mraz |
| L3 prema L0 | konfiguracija podešena na cilju umesto zadatog recepta | −0,0 % ukupno; −2,7 % u energetici | serveri: lošije od L0 na 16 od 23 |

### 8.4 Izvori

Recept na sopstvenim test skupovima izvora ([T0](results/T0_transfer_sources_confirmation.md)): Aotizhongxin RMSE
2,689 (podrazumevani 2,690, linearni 2,443) i mraz log-gubitak 0,125 (0,128, 0,120); ETTh1 RMSE 1,466 (1,471, 1,622) i
rast 0,329 (0,359, 0,396); ETTm1 1,471 (1,487, 1,647) i 0,325 (0,361, 0,392); SKAB valve1 PR-AUC 0,940 (0,940, 0,969) i
valve2 0,937 (0,938, 0,917); SMD machine-1-1 0,092 (0,001, 0,007), isti broj kao u E15. Preneti iskazi su formule
navedene u tom izveštaju.

### 8.5 Šta ovo pokazuje, a šta ne

* Pokazuje da su *iskazi* IBA modela prenosivi između skupova podataka sa istim promenljivama, mnogo više nego njegove
  težine: iskaz kao *"temperatura ulja NIJE visoka u odnosu na poslednja 24 sata"* znači isto na drugom
  transformatoru, dok težina naučena na skali stepena istinitosti prvog transformatora ne znači. Ponovno učenje
  nekoliko težina na cilju (L2) je jeftino i daje tačnost sopstvenog modela cilja na 42 od 52 prenosa.
* Pokazuje gde iskazi prestaju da znače isto: druga vrsta događaja (kvarovi ventila → kvarovi rotora), zadatak čiji su
  iskazi bili svojstveni izvoru (energetski rast), stanica sa drugačijom klimom (Huairou).
* Svaki cilj-zadatak ocenjen je jednom na svom test skupu, sa konfiguracijama zadatim unapred; samo L3 je izabran na
  razvojnim podelama cilja. Jedno seme; razlike na zadacima anomalija počivaju na malo događaja ([§2](#2-parovi)).
* Par useva nije pokrenut, jer ne postoji drugi skup podataka koji nije kopija prvog ([§2](#2-parovi)); pravilo za
  više klasa ostaje neprovereno.
