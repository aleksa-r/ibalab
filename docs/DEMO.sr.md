# Demonstracija: vaš skup podataka u aplikaciji, korak po korak

[English](DEMO.md) · **Srpski**

Ovaj vodič gradi interpretabilan model nad vašim CSV fajlom u Streamlit aplikaciji, čita njegove logičke funkcije,
poredi ih sa drugim modelima i čuva konfiguraciju tako da je komandna linija može ponovo pokrenuti.

Primer je fajl [`examples/beijing_dingling_2015_2016.csv`](../examples/beijing_dingling_2015_2016.csv): kvalitet
vazduha i vreme po satu na stanici Dingling u Pekingu, 2015–2016 (17.544 reda, iz UCI skupa *Beijing Multi-Site Air
Quality*). Pitanje:

> Da li će PM2.5 biti u svojih gornjih 20 % **za šest sati**, i koji čitljivi iskazi o vazduhu i vremenu to govore?

Svaki snimak ekrana ispod potiče iz ovog fajla sa opisanim podešavanjima.

---

## 0 · Instalacija i pokretanje

```bash
git clone https://github.com/aleksa-r/ibalab && cd ibalab
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[app]"
streamlit run app/streamlit_app.py
```

Aplikacija se otvara u pregledaču na http://localhost:8501.

![Početak](demo/sr/0_start.png)

* **Jezik**: engleski ili srpski, na vrhu bočnog menija. Vaši izbori se čuvaju pri promeni jezika.
* Bočni meni ima **pet numerisanih koraka**, koji se koriste odozgo nadole. Svaki ima rezime u jednom redu i dugme
  **ℹ️ Objašnjenje** sa punim objašnjenjem opcija; većina opcija ima i oblačić **?**.
* Prva kartica, **📘 Vodič**, objašnjava ceo metod: interpolativnu Bulovu algebru u Radojevićevoj notaciji, svaki korak
  i kako se čitaju rezultati.
* Posle svake promene model se ponovo uči, što traje od nekoliko sekundi do minuta.

### Kako treba da izgleda vaš CSV

* Jedan red po opservaciji (sat, pacijent, očitavanje mašine…), jedna kolona po promenljivoj.
* **Ciljna** kolona: broj (regresija), 0/1 (binarni zadatak ili anomalija) ili oznaka (više klasa). Numerički cilj se
  može pretvoriti u 0/1 pragom kvantila (korak 1).
* Opciono: **vremenska** kolona (redovi se sortiraju po njoj i model se nikad ne uči na budućnosti) i **kolona grupe**
  (stanica, osoba ili mašina čiji se redovi nikad ne dele između učenja i testa).
* Imenima kolona dodajte prefiks po temi, kao `air_PM10` i `weather_TEMP`; aplikacija vam tada predlaže grupe.
  Decimalni zarezi (`3,14`) se pretvaraju.

## 1 · Podaci i zadatak

![Podaci i zadatak](demo/sr/1_data_and_task.png)

1. **Skup podataka** → *Vaš CSV fajl*, pa prevucite fajl u **CSV fajl**.
2. **Ciljna kolona** → `air_PM25`.
3. **Zadatak** → `binarni`.
4. **Vremenska kolona** → `time`. Evaluacija postaje vremenski usmerena: svaki test period dolazi posle svog perioda
   učenja.
5. **Koliko redova unapred se predviđa** → `6`. Sa redovima po satu to znači šest sati unapred. Trenutna vrednost
   cilja postaje posebna grupa, `target_now`, jer je "sada je visoko" pošteno polazište koje svaka prognoza mora da
   nadmaši. Za regresioni cilj možete označiti i *Predviđa se promena u odnosu na sada*.
6. **Pretvaranje cilja u 0/1** → `0,80`: sati u gornjih 20 % PM2.5 (prag određen samo na redovima za učenje)
   računaju se kao 1.

## 2 · Promenljive i grupe

![Promenljive i grupe](demo/sr/1b_variables_and_groups.png)

Tabela iznad rezultata navodi svaku numeričku kolonu.

* **koristi**: isključite promenljivu da je izostavite.
* **grupa**: promenljive koje opisuju istu stvar dobijaju isto ime grupe. **Svaka grupa postaje jedna logička
  funkcija**, pa su grupe ono što se na kraju čita. Pogađaju se po prefiksu imena (`air`, `weather`); upišite drugo ime
  da promenite grupisanje.
* **značenje**: opcioni opis rečima, prikazan pored promenljive u aplikaciji.

U bočnom meniju, **2 · Grupe promenljivih** određuje odakle dolaze grupe:

| ekspertske grupe (vaša tabela) | klasterovanje |
|---|---|
| ![](demo/sr/2_groups_expert.png) | ![](demo/sr/2b_groups_auto.png) |

* *ekspertske grupe skupa podataka*: gornja tabela. **Koristi ove grupe** izbacuje cele grupe.
* *klasterovanje promenljivih*: za široke podatke bez očiglednih tema. Promenljive se klasteruju samo na korelacijama
  redova za učenje (hijerarhijsko, spektralno, k-means ili VARCLUS); broj grupa se može proceniti ili zadati, a
  najveća grupa ograničiti.
* *jedna grupa sa svim promenljivama* / *svaka promenljiva je svoja grupa*: dve krajnosti, korisne kao provera.

Ova demonstracija zadržava ekspertske grupe.

## 3 · Transformacije

![Transformacije](demo/sr/3_transformations.png)

* Transformacije birate ručno (razlika, z-skor, kašnjenje, klizna standardna devijacija…). Sve su kauzalne: vrednost u trenutku
  *t* koristi samo podatke do *t*. **Prozor** i **Kašnjenje** zadaju njihovu dužinu u redovima.
* Ili označite **Automatski izbor po grupi**. Svaka grupa tada isprobava raw, +razliku, +z-skor, +kašnjenje, +kliznu
  standardnu devijaciju i +razliku+z-skor na redovima za učenje i zadržava skup transformacija čija formula ima
  najbolju ocenu na unutrašnjim podelama; bogatiji skup mora biti bolji za više od 0,5 %.

## 4 · Atributi i formule

![Atributi i formule](demo/sr/4_formulas.png)

Svaka promenljiva postaje **primarni atribut** *"x je visoko"* sa stepenom istinitosti u [0, 1]. Formula grupe je
konjunkcija nekoliko literala (atributa ili negacije atributa), kao `air_CO high AND weather_WSPM NOT high`; njena
vrednost za red je generalizovani Bulov polinom (GBP) te logičke funkcije, ovde `a·(1 − b)`.

* **Primarni atribut 'x je visoko' meri se**: *min-max* vrednostima za učenje (izvorno IBA skaliranje, češće bolje u
  eksperimentima) ili *rangom* među njima: udeo vrednosti za učenje manjih od x, pa 0,9 znači "veće od 90 % redova
  za učenje". Oba su u [0,01, 0,99].
* **Generalizovani proizvod ⊗**: običan proizvod (podrazumevano) ili minimum.
* **Literala po formuli** → *√ veličine grupe*: fiksan broj ili granica koja raste sa veličinom grupe (√n ili
  1 + log₂n).
* **Početna formula**: iz korelacija na učenju (podrazumevano), slučajna, prazna ili sačuvana formula koju je
  predložio jezički model.
* **Pretraga formula** → *veštačka kolonija pčela (ABC)*, *roj čestica (PSO)* ili *diferencijalna evolucija (DE)*;
  **budžet** je broj različitih skupova formula ocenjenih na unutrašnjim podelama, a **iskaza po grupi** = 2 dozvoljava
  drugi iskaz u grupi. *bez pretrage* zadržava početnu formulu i brzo je.
* **Atributi 'x je oko v'** (npr. `humidity about 82`, za klasu koja živi u sredini opsega): za višeklasne ciljeve
  uz *Poseban skup formula za svaku klasu*, za binarne oko tipične vrednosti klase događaja. Uz njih ide i
  **logaritamska veza**; njena **donja granica** ograničava koliko jedan iskaz može da doda.
* **Formula konsenzusa (stabilnija)**: formula se bira na pet delova redova za učenje i zadržava literale izabrane na
  bar tri; stabilnija, uz pet puta dužu pretragu. Za podatke sa više oznaka, **Jedan skup formula za sve oznake** bira
  iskaze jednom i svakoj oznaci daje sopstvene težine.
* **Atributi 'x je iznad t'** (npr. `Light above 341`): blagi prag na tački preseka koja najbolje razdvaja cilj na
  redovima za učenje, *pored 'x je visoko'* ili *umesto njega*; pomaže tamo gde je prag bitan (crop, occupancy).
  **Iskazi dodati formuli** (0–6) dodaje iskaze koji objašnjavaju ono što formula ne objašnjava, a svaki ostaje samo
  ako popravi gubitak na unutrašnjim podelama; **I preko grupa** dozvoljava iskaz koji spaja literale dve grupe, npr.
  `LUFL__z24 high AND OT NOT high` (E27–E30).

Dugme **ℹ️ Objašnjenje** svakog koraka otvara puno objašnjenje:

![Objašnjenje koraka 4](demo/sr/4b_explain_popover.png)

## 5 · Model i evaluacija

![Model i evaluacija](demo/sr/5_model_evaluation.png)

* **Model iznad formula**: *linearni* je logička agregacija iskaza, jedna čitljiva težina po iskazu. *LightGBM* i
  *XGBoost* mogu kombinovati iskaze nelinearno, ali se ne mogu čitati kao jedna težina po iskazu. Njihova
  podešavanja su ispod izbora: **C** logističke regresije (manje = opreznije verovatnoće), ili broj stabala, stopa
  učenja i listovi ili dubina.
* **Kalibriši verovatnoće (temperatura)**, za klase: jedna temperatura procenjena unutar redova za učenje ublažava
  ili zaoštrava sve verovatnoće, bez promene njihovog redosleda.
* **Ocenjuje se na**: *razvojnim podelama* (kroz vreme ili unakrsnom validacijom) za izbor konfiguracije; na *test
  skup (potvrda)* pređite tek kada se odlučite, jer se on koristi jednom.
* Mogu se menjati i **udeo test skupa** i **unutrašnje podele** (koristi ih pretraga).

## 6 · Čitanje rezultata

### Vodič

![Kartica Vodič](demo/sr/6_guide_tab.png)

Kartica **Vodič** objašnjava IBA (primarni atributi, atomi, struktura, GBP, generalizovani proizvod, logička
agregacija) i svaki korak, pa se aplikacija može koristiti i bez README-a.

### Formule

![Kartica Formule](demo/sr/6b_formulas_tab.png)

Zaglavlje prikazuje ocene na razvojnim podelama: log-gubitak 0,258 i ROC-AUC 0,919. Tabela sadrži po jedan iskaz za svaku grupu u tri oblika:
kao rečenicu, kao logičku funkciju (`a ∧ ¬b`) i kao njen GBP (`a − a⊗b`, što je pod proizvodom `a·(1−b)`), sa težinom
linearnog modela; poslednja kolona kaže koji atribut je a, b, c. Čita se ovako: rizik visokog PM2.5 za šest sati raste kada je PM2.5 visok sada (+1,98) i kada je tačka rošenja neuobičajeno visoka za to doba dana dok ne pada kiša i nema vetra (+0,60); malo opada kada je ozon visok (−0,21). *Stabilnost* pokazuje da li se isti iskazi vraćaju u svakoj podeli.

**Sami izmenite formule**: izaberite atribute koji treba da budu visoki (a) ili ne smeju biti (¬a) u svakoj grupi i
pritisnite **Oceni moje formule**; vaše formule se tada ocenjuju na istim podelama. *Nazad na automatske formule*
poništava izmenu.

### Uspešnost i poređenje

![Kartica Uspešnost](demo/sr/7_performance_tab.png)

**Pokreni poređenje** uči modele koji umesto formula vide svaku promenljivu izabranih grupa, na istim podelama:
podrazumevano linearni model, LightGBM i laso (mogu se dodati stablo odlučivanja, EBM i jedna glavna komponenta po
grupi). Na ovom fajlu tri iskaza (log-gubitak 0,258) dostižu linearni model nad svih jedanaest promenljivih (0,258) i približavaju se lasu (0,251); LightGBM nad svim promenljivama (0,224) pokazuje koliko nelinearne tačnosti preostaje, što je ovde cena čitljivosti. LightGBM iznad iskaza (korak 5) je srednje rešenje koje vredi probati.

### Objašnjenje predviđanja

![Kartica Objašnjenje](demo/sr/8_explain_tab.png)

Izaberite test red. Za svaku grupu aplikacija prikazuje logičku funkciju, stepen istinitosti svakog literala,
vrednost iskaza φ⊗ i njegov doprinos predviđanju (težina × standardizovana vrednost).

### Pretraga

![Kartica Pretraga](demo/sr/9_search_tab.png)

Kako je pretraga smanjivala gubitak na unutrašnjim podelama, od početne do najbolje formule.

Kartica **Podaci** navodi grupe, promenljive i značenja. **Rezultati** prikazuju rezultate eksperimenata iza
podrazumevanih vrednosti (§5 README-a, na izabranom jeziku).

## 7 · Čuvanje konfiguracije i pokretanje bez aplikacije

![Bočni meni sa dugmetom za preuzimanje](demo/sr/10_sidebar.png)

**Preuzmi ovu konfiguraciju (YAML)** na dnu bočnog menija čuva svaki izbor. U `path:` upišite gde je vaš CSV i pokrenite:

```bash
ibalab run beijing_dingling_2015_2016.yaml                       # razvojne podele
ibalab run beijing_dingling_2015_2016.yaml --stage confirmation  # test skup, jednom
```

[`examples/beijing_dingling_pm25_6h.yaml`](../examples/beijing_dingling_pm25_6h.yaml) je fajl ove demonstracije bez
pretrage, pa se izvršava za nekoliko sekundi. Isti fajl radi i iz Pythona:

```python
from ibalab import StudyConfig, run_study

cfg = StudyConfig.from_yaml("examples/beijing_dingling_pm25_6h.yaml")
res = run_study(cfg)
```

## Saveti

* Počnite *bez pretrage* i sa fiksnom granicom literala da brzo vidite da li grupe imaju smisla, pa uključite
  pretragu.
* Ako formula grupe ostaje prazna ili se menja od podele do podele, grupa je verovatno preširoka: podelite je u
  tabeli.
* Konfiguracije ocenjujte na *razvoju*, pa jednom pokrenite *potvrdu*. Ponovljeno gledanje test skupa pretvara ga u
  razvojni skup.
