"""Texts of the app in English and Serbian (Latin script).

``UI`` holds short labels and help texts, ``GUIDE`` the longer explanations shown in the guide tab and behind the
ℹ️ buttons of each step. The IBA notation follows Radojević (2000, 2008): primary attributes, atoms, the structure of
a logical function, the generalized Boolean polynomial (GBP) and the generalized product ⊗.
"""

from __future__ import annotations

LANGS = {"en": "English", "sr": "Srpski"}

UI: dict[str, dict[str, str]] = {
    # ------------------------------------------------------------------ general
    "app_caption": {
        "en": "Interpretable models from Interpolative Boolean Algebra (IBA) formulas",
        "sr": "Interpretabilni modeli iz formula interpolativne Bulove algebre (IBA)",
    },
    "language": {"en": "Language", "sr": "Jezik"},
    "more": {"en": "ℹ️ Explain", "sr": "ℹ️ Objašnjenje"},
    "steps_intro": {
        "en": "Work through the five steps top to bottom. After each change the model refits.",
        "sr": "Prođite kroz pet koraka odozgo nadole. Posle svake promene model se ponovo uči.",
    },
    # ------------------------------------------------------------------ step 1
    "s1": {"en": "1 · Data and task", "sr": "1 · Podaci i zadatak"},
    "s1_cap": {
        "en": "Pick a dataset and what to predict.",
        "sr": "Izaberite skup podataka i šta se predviđa.",
    },
    "dataset": {"en": "Dataset", "sr": "Skup podataka"},
    "own_csv": {"en": "📄 Your own CSV", "sr": "📄 Vaš CSV fajl"},
    "task": {"en": "Task", "sr": "Zadatak"},
    "csv_file": {"en": "CSV file", "sr": "CSV fajl"},
    "csv_file_help": {
        "en": "One row per observation, one column per variable.",
        "sr": "Jedan red po opservaciji, jedna kolona po promenljivoj.",
    },
    "csv_wait": {
        "en": "Upload a CSV with numeric columns and a target column. docs/DEMO.md walks through an example.",
        "sr": "Otpremite CSV sa numeričkim kolonama i ciljnom kolonom. docs/DEMO.sr.md prolazi kroz primer.",
    },
    "target_col": {"en": "Target column (what to predict)", "sr": "Ciljna kolona (šta se predviđa)"},
    "task_help": {
        "en": "regression: a number · binary: 0/1 · multiclass: one label of several · anomaly: rare 0/1 events",
        "sr": "regresija: broj · binarni: 0/1 · višeklasni: jedna od više oznaka · anomalija: retki 0/1 događaji",
    },
    "time_col": {"en": "Time column (optional)", "sr": "Vremenska kolona (opciono)"},
    "time_col_help": {
        "en": "Rows are sorted by it and evaluated walk-forward: a model is never trained on the future.",
        "sr": "Redovi se sortiraju po njoj i ocenjuju unapred kroz vreme: model se nikad ne uči na budućnosti.",
    },
    "block_col": {"en": "Group column (optional)", "sr": "Kolona grupe (opciono)"},
    "block_col_help": {
        "en": "E.g. a station, machine or person: its rows are never split between training and test.",
        "sr": "Npr. stanica, mašina ili osoba: njeni redovi se nikad ne dele između učenja i testa.",
    },
    "horizon": {
        "en": "Forecast how many rows ahead (0 = explain the current value)",
        "sr": "Koliko redova unapred se predviđa (0 = objašnjava se trenutna vrednost)",
    },
    "change": {"en": "Predict the change from now", "sr": "Predviđa se promena u odnosu na sada"},
    "quantile": {
        "en": "Turn the target into 0/1: above which quantile counts as 1?",
        "sr": "Pretvaranje cilja u 0/1: iznad kog kvantila je 1?",
    },
    "vars_title": {
        "en": "Your variables and groups (edit, then the model refits)",
        "sr": "Vaše promenljive i grupe (izmenite, model se zatim ponovo uči)",
    },
    "vars_text": {
        "en": "Untick a variable to leave it out. Variables that describe the same thing get the same **group** "
        "name: each group becomes one readable formula. Groups are guessed from name prefixes (`air_...`, "
        "`weather_...`); choose *clustering* in step 2 to find them from the data instead.",
        "sr": "Isključite promenljivu da je izostavite. Promenljive koje opisuju istu stvar dobijaju isto ime "
        "**grupe**: svaka grupa postaje jedna čitljiva formula. Grupe se pogađaju po prefiksu imena (`air_...`, "
        "`weather_...`); izaberite *klasterovanje* u koraku 2 da ih pronađe iz podataka.",
    },
    "col_variable": {"en": "variable", "sr": "promenljiva"},
    "col_use": {"en": "use", "sr": "koristi"},
    "col_group": {"en": "group", "sr": "grupa"},
    "col_meaning": {"en": "meaning (optional)", "sr": "značenje (opciono)"},
    # ------------------------------------------------------------------ step 2
    "s2": {"en": "2 · Groups of variables", "sr": "2 · Grupe promenljivih"},
    "s2_cap": {
        "en": "Each group becomes one formula, i.e. one readable statement.",
        "sr": "Svaka grupa postaje jedna formula, tj. jedan čitljiv iskaz.",
    },
    "gmode": {"en": "Where groups come from", "sr": "Odakle dolaze grupe"},
    "gmode_source": {"en": "expert groups of the dataset", "sr": "ekspertske grupe skupa podataka"},
    "gmode_auto": {"en": "clustering of the variables", "sr": "klasterovanje promenljivih"},
    "gmode_single": {"en": "one group with everything", "sr": "jedna grupa sa svim promenljivama"},
    "gmode_none": {"en": "every variable its own group", "sr": "svaka promenljiva je svoja grupa"},
    "cluster_method": {"en": "Clustering method", "sr": "Metod klasterovanja"},
    "cluster_help": {
        "en": "Computed on the Spearman correlations of the training rows only. hierarchical: average linkage on "
        "1−|ρ|; spectral: affinity |ρ|; kmeans: rows of |ρ| as points; varclus: split a group while its second "
        "eigenvalue exceeds 1.",
        "sr": "Računa se na Spirmanovim korelacijama samo redova za učenje. hierarchical: prosečno povezivanje na "
        "1−|ρ|; spectral: afinitet |ρ|; kmeans: redovi |ρ| kao tačke; varclus: grupa se deli dok joj je druga "
        "sopstvena vrednost veća od 1.",
    },
    "auto_k": {"en": "Estimate the number of groups", "sr": "Proceni broj grupa"},
    "n_groups": {"en": "Number of groups", "sr": "Broj grupa"},
    "largest_group": {"en": "Largest group", "sr": "Najveća grupa"},
    "use_groups": {"en": "Use these groups", "sr": "Koristi ove grupe"},
    "emb_mode": {"en": "Embeddings enter as", "sr": "Vektorske reprezentacije (embeddings) ulaze kao"},
    "emb_prototype": {"en": "similarity to prototypes (recommended)", "sr": "sličnost sa prototipovima (preporuka)"},
    "emb_probe": {"en": "a supervised probe score", "sr": "predviđanje pomoćnog modela (probe)"},
    "emb_pca": {"en": "principal components", "sr": "glavne komponente"},
    "emb_raw": {"en": "raw dimensions (1 − x as negation)", "sr": "sirove dimenzije"},
    "emb_exclude": {"en": "left out", "sr": "izostavljeni"},
    "n_comp": {"en": "Prototypes / components", "sr": "Prototipovi / komponente"},
    # ------------------------------------------------------------------ step 3
    "s3": {"en": "3 · Transformations", "sr": "3 · Transformacije"},
    "s3_cap": {
        "en": "Derived variables, all computed from past values only.",
        "sr": "Izvedene promenljive, sve računate samo iz prošlih vrednosti.",
    },
    "tfs": {"en": "Transformations of every variable", "sr": "Transformacije svake promenljive"},
    "tfs_help": {
        "en": "raw: the value · diff: change since `lag` rows · zscore: value against its recent mean and spread · "
        "lag: the value `lag` rows ago · rolling_mean / rolling_std: over the last `window` rows · log: log(1+x). "
        "Time-based ones need time-ordered data.",
        "sr": "raw: vrednost · diff: promena u odnosu na pre `lag` redova · zscore: vrednost prema skorašnjem "
        "proseku i rasipanju · lag: vrednost pre `lag` redova · rolling_mean / rolling_std: preko poslednjih "
        "`window` redova · log: log(1+x). Vremenske transformacije traže vremenski uređene podatke.",
    },
    "auto_tf": {"en": "Choose per group automatically", "sr": "Automatski izbor po grupi"},
    "auto_tf_help": {
        "en": "Each group tries raw, +difference, +z-score, +lag, +rolling std and +difference+z-score on the training "
        "rows and keeps the recipe whose formula scores best on inner folds.",
        "sr": "Svaka grupa isprobava raw, +razliku, +z-skor, +kašnjenje, +pokretnu std. dev. i +razliku+z-skor na "
        "redovima za učenje i zadržava recept čija formula ima najbolju ocenu na unutrašnjim podelama.",
    },
    "window": {"en": "Window (z-score, rolling)", "sr": "Prozor (z-skor, pokretne vrednosti)"},
    "lag": {"en": "Lag (lag, difference)", "sr": "Kašnjenje (lag, razlika)"},
    # ------------------------------------------------------------------ step 4
    "s4": {"en": "4 · Attributes and formulas", "sr": "4 · Atributi i formule"},
    "s4_cap": {
        "en": "How variables become degrees of truth, and how each group's formula is found.",
        "sr": "Kako promenljive postaju stepeni istinitosti i kako se nalazi formula svake grupe.",
    },
    "scaler": {"en": "Primary attribute 'x is high' measured by", "sr": "Primarni atribut 'x je visoko' meri se"},
    "scaler_minmax": {"en": "min-max of training values", "sr": "min-max vrednosti za učenje"},
    "scaler_rank": {"en": "rank among training values", "sr": "rangom među vrednostima za učenje"},
    "scaler_help": {
        "en": "min-max: linear between the training minimum and maximum; rank: share of training values below x "
        "(robust to outliers). Both are fitted on training rows only and kept inside [0.01, 0.99].",
        "sr": "min-max: linearno između minimuma i maksimuma za učenje; rang: udeo vrednosti za učenje manjih od x "
        "(otporno na ekstremne vrednosti). Oba se uče samo na redovima za učenje i ostaju u [0,01, 0,99].",
    },
    "tnorm": {"en": "Generalized product ⊗", "sr": "Generalizovani proizvod ⊗"},
    "tnorm_help": {
        "en": "product: a⊗b = a·b (attributes treated as independent; the default); minimum: a⊗b = min(a, b) "
        "(attributes that measure the same quantity).",
        "sr": "proizvod: a⊗b = a·b (atributi se tretiraju kao nezavisni; podrazumevano); minimum: a⊗b = min(a, b) "
        "(atributi koji mere istu veličinu).",
    },
    "max_lit": {"en": "Literals per formula", "sr": "Literala po formuli"},
    "max_lit_help": {
        "en": "A fixed number for every group, or a limit that grows with each group's number of variables.",
        "sr": "Isti broj za svaku grupu ili granica koja raste sa brojem promenljivih u grupi.",
    },
    "lit_sqrt": {"en": "√ of group size", "sr": "√ veličine grupe"},
    "lit_log2": {"en": "1 + log₂ of group size", "sr": "1 + log₂ veličine grupe"},
    "per_class": {"en": "One formula set per class", "sr": "Poseban skup formula za svaku klasu"},
    "about": {"en": "Add 'x is about v' attributes", "sr": "Dodaj i atribute 'x je oko v'"},
    "about_help": {
        "en": "Each variable also gets 'x is about v', where v is its typical value (median) in a class: per class "
        "for several classes, the event class for a binary task. A bell-shaped degree of truth, 1 at v.",
        "sr": "Svaka promenljiva dobija i 'x je oko v', gde je v njena tipična vrednost (medijana) u klasi: za svaku "
        "klasu kod više klasa, klasa događaja kod binarnog zadatka. Zvonast stepen istinitosti, 1 u tački v.",
    },
    "init": {"en": "Starting formula", "sr": "Početna formula"},
    "init_correlation": {"en": "from training correlations", "sr": "iz korelacija na učenju"},
    "init_random": {"en": "random", "sr": "slučajna"},
    "init_empty": {"en": "empty (the search builds it)", "sr": "prazna (pretraga je gradi)"},
    "init_llm": {"en": "language-model prior (stored)", "sr": "formula koju je predložio jezički model (sačuvana)"},
    "no_prior": {
        "en": "No stored prior for this dataset; using correlations.",
        "sr": "Za ovaj skup nema sačuvanog predloga jezičkog modela; koriste se korelacije.",
    },
    "prior": {"en": "Prior", "sr": "Predlog jezičkog modela"},
    "search": {"en": "Formula search", "sr": "Pretraga formula"},
    "search_none": {"en": "no search", "sr": "bez pretrage"},
    "search_abc": {"en": "artificial bee colony (ABC)", "sr": "veštačka kolonija pčela (ABC)"},
    "search_pso": {"en": "particle swarm (PSO)", "sr": "roj čestica (PSO)"},
    "search_de": {"en": "differential evolution (DE)", "sr": "diferencijalna evolucija (DE)"},
    "search_help": {
        "en": "ABC moves between formulas by small changes; PSO and DE move a code of the formulas (one number per "
        "attribute; large numbers enter the formula). All three score formulas on inner folds of the training rows.",
        "sr": "ABC menja formule malim koracima; PSO i DE pomeraju kod formula (jedan broj po atributu; atributi sa "
        "velikim brojem ulaze u formulu). Sva tri ocenjuju formule na unutrašnjim podelama redova za učenje.",
    },
    "statements": {"en": "Statements per group", "sr": "Iskaza po grupi"},
    "statements_help": {
        "en": "2 lets the search add a second statement to a group, with its own weight: a wider search space.",
        "sr": "2 dozvoljava pretrazi da grupi doda drugi iskaz, sa sopstvenom težinom: šire područje pretrage.",
    },
    "search_random": {"en": "random search", "sr": "slučajna pretraga"},
    "budget": {"en": "Search budget (formulas evaluated)", "sr": "Budžet pretrage (broj ocenjenih formula)"},
    "colony": {"en": "Colony, swarm or population size", "sr": "Veličina kolonije, roja ili populacije"},
    "penalty": {"en": "Penalty per literal", "sr": "Kazna po literalu"},
    "penalty_help": {
        "en": "The search minimises inner-fold loss × (1 + penalty × number of literals): shorter formulas win ties.",
        "sr": "Pretraga minimizuje gubitak na unutrašnjim podelama × (1 + kazna × broj literala): kraće formule "
        "pobeđuju pri izjednačenju.",
    },
    "link": {"en": "Formula values enter the model as", "sr": "Vrednosti formula ulaze u model kao"},
    "link_identity": {"en": "degrees of truth", "sr": "stepeni istinitosti"},
    "link_log": {"en": "log degrees (naive-Bayes-like)", "sr": "logaritmi stepena (kao naivni Bajesov klasifikator)"},
    "link_floor": {"en": "Floor of the log link", "sr": "Donja granica log veze"},
    "link_floor_help": {
        "en": "Each statement's degree is raised to at least this value before the logarithm, so that one statement "
        "can add at most log(floor) of evidence: 1e-6 is practically unbounded, 0.01 bounds a statement at -4.6.",
        "sr": "Stepen svakog iskaza podiže se najmanje na ovu vrednost pre logaritma, pa jedan iskaz može da doda "
        "najviše log(granica): 1e-6 je praktično bez granice, 0.01 ograničava iskaz na -4.6.",
    },
    "consensus": {"en": "Consensus formula (more stable)", "sr": "Formula konsenzusa (stabilnija)"},
    "consensus_help": {
        "en": "The formula is chosen on five parts of the training rows, each leaving a fifth out (whole periods or "
        "blocks), and keeps the literals chosen on at least three of them. Five times the search time.",
        "sr": "Formula se bira na pet delova redova za učenje, od kojih svaki izostavlja petinu (cele periode ili "
        "blokove), i zadržava literale izabrane na bar tri. Pet puta duža pretraga.",
    },
    "shared": {"en": "One formula set for all labels", "sr": "Jedan skup formula za sve oznake"},
    "shared_help": {
        "en": "The statements are chosen once, on all labels together; each label gets its own weights. Much "
        "shorter to read than one formula set per label.",
        "sr": "Iskazi se biraju jednom, za sve oznake zajedno; svaka oznaka dobija sopstvene težine. Mnogo kraće "
        "za čitanje od posebnog skupa formula za svaku oznaku.",
    },
    "thresholds": {"en": '"x above t" attributes', "sr": 'Atributi "x je iznad t"'},
    "thr_off": {"en": "off", "sr": "isključeni"},
    "thr_add": {"en": 'next to "x high"', "sr": 'pored "x je visoko"'},
    "thr_replace": {"en": 'instead of "x high"', "sr": 'umesto "x je visoko"'},
    "thresholds_help": {
        "en": "A soft step at the cut point that best separates the target on the training rows (per class for "
        'per-class formulas), e.g. "temperature above 3.8". Helps where a threshold matters (E29: crop, '
        "occupancy, SKAB); its cut points move between splits.",
        "sr": "Blagi prag na tački preseka koja najbolje razdvaja cilj na redovima za učenje (za svaku klasu kod "
        'formula po klasi), npr. "temperatura iznad 3.8". Pomaže tamo gde je prag bitan (E29: crop, occupancy, '
        "SKAB); tačke preseka se pomeraju od podele do podele.",
    },
    "grow": {"en": "Statements added to the formula", "sr": "Iskazi dodati formuli"},
    "grow_help": {
        "en": "After the formula is chosen, up to this many statements are added, each the one that best explains "
        "what the formula leaves unexplained, kept only if it improves the inner-fold loss by 0.5 % (E27).",
        "sr": "Kada je formula izabrana, dodaje se najviše ovoliko iskaza, svaki onaj koji najbolje objašnjava ono "
        "što formula ne objašnjava, i ostaje samo ako popravi gubitak na unutrašnjim podelama za 0,5 % (E27).",
    },
    "cross": {"en": "Also across groups", "sr": "I preko grupa"},
    "cross_help": {
        "en": "Added statements may pair a literal of one group with a literal of another (each group's two "
        "strongest): the only statements that express an interaction between groups.",
        "sr": "Dodati iskazi mogu da spoje literal jedne grupe sa literalom druge (dva najjača iz svake grupe): "
        "jedini iskazi koji izražavaju interakciju između grupa.",
    },
    "seed": {"en": "Seed", "sr": "Seme (seed)"},
    # ------------------------------------------------------------------ step 5
    "s5": {"en": "5 · Model and evaluation", "sr": "5 · Model i evaluacija"},
    "s5_cap": {
        "en": "How the formulas are combined, and on which data they are judged.",
        "sr": "Kako se formule kombinuju i na kojim podacima se ocenjuju.",
    },
    "estimator": {"en": "Model on top of the formulas", "sr": "Model iznad formula"},
    "est_linear": {
        "en": "linear: logical aggregation (readable)",
        "sr": "linearni: logička agregacija (čitljivo)",
    },
    "est_C": {"en": "Inverse penalty C of the logistic regression", "sr": "Inverzna kazna C logističke regresije"},
    "est_C_help": {
        "en": "Smaller C pulls the weights towards zero (more cautious probabilities); the comparison models were "
        "tuned over 0.1, 1 and 10, and so was IBA (E23).",
        "sr": "Manje C vuče težine ka nuli (opreznije verovatnoće); modeli za poređenje podešavani su na 0.1, 1 i "
        "10, kao i IBA (E23).",
    },
    "est_trees": {"en": "Trees", "sr": "Broj stabala"},
    "est_lr": {"en": "Learning rate", "sr": "Stopa učenja"},
    "est_leaves": {"en": "Leaves per tree", "sr": "Listova po stablu"},
    "est_depth": {"en": "Tree depth", "sr": "Dubina stabla"},
    "calibrate": {"en": "Calibrate the probabilities (temperature)", "sr": "Kalibriši verovatnoće (temperatura)"},
    "calibrate_help": {
        "en": "One temperature, fitted on out-of-fold predictions inside the training rows, softens (or sharpens) "
        "all probabilities; the ranking of the rows does not change.",
        "sr": "Jedna temperatura, procenjena na predviđanjima van podele unutar redova za učenje, ublažava (ili "
        "zaoštrava) sve verovatnoće; redosled redova se ne menja.",
    },
    "stage": {"en": "Evaluate on", "sr": "Ocenjuje se na"},
    "stage_development": {"en": "development splits", "sr": "razvojnim podelama"},
    "stage_confirmation": {"en": "held-out confirmation", "sr": "test skupu (potvrda)"},
    "stage_help": {
        "en": "Development: several walk-forward or cross-validated splits of the first part of the data, used for "
        "choosing a set-up. Confirmation: the final held-out part, used once.",
        "sr": "Razvoj: više podela prvog dela podataka (kroz vreme ili unakrsnom validacijom), za izbor "
        "konfiguracije. Potvrda: test skup na kraju podataka, koristi se jednom.",
    },
    "n_splits": {"en": "Splits (development)", "sr": "Broj podela (razvoj)"},
    "test_fraction": {"en": "Held-out share", "sr": "Udeo test skupa"},
    "inner_splits": {"en": "Inner folds (search)", "sr": "Unutrašnje podele (pretraga)"},
    "download": {"en": "⬇ Download this set-up (YAML)", "sr": "⬇ Preuzmi ovu konfiguraciju (YAML)"},
    "download_help": {
        "en": "Run it again without the app: ibalab run <file>.yaml",
        "sr": "Pokrenite je ponovo bez aplikacije: ibalab run <fajl>.yaml",
    },
    "manual_on": {
        "en": "Using the formulas from the editor. Clear them in the Formulas tab.",
        "sr": "Koriste se formule iz editora. Uklonite ih na kartici Formule.",
    },
    # ------------------------------------------------------------------ main area
    "fitting": {"en": "Fitting… (formulas, model, evaluation)", "sr": "Učenje… (formule, model, evaluacija)"},
    "loading": {
        "en": "Loading the dataset (first time: download)…",
        "sr": "Učitavanje podataka (prvi put: preuzimanje)…",
    },
    "fit_error": {"en": "Could not fit this configuration", "sr": "Ova konfiguracija ne može da se nauči"},
    "header_caption": {
        "en": "Task: **{kind}** — {text} · {rows:,} rows · {nvars} variables in {ngroups} groups",
        "sr": "Zadatak: **{kind}** — {text} · {rows:,} redova · {nvars} promenljivih u {ngroups} grupa",
    },
    "lower_better": {"en": "lower is better", "sr": "manje je bolje"},
    "higher_better": {"en": "higher is better", "sr": "veće je bolje"},
    "skill_help": {
        "en": "skill = 1 − RMSE / RMSE of the naive forecast",
        "sr": "veština = 1 − RMSE / RMSE naivne prognoze",
    },
    "seconds": {"en": "seconds", "sr": "sekundi"},
    "tab_guide": {"en": "📘 Guide", "sr": "📘 Vodič"},
    "tab_formulas": {"en": "🧾 Formulas", "sr": "🧾 Formule"},
    "tab_perf": {"en": "📈 Performance", "sr": "📈 Uspešnost"},
    "tab_explain": {"en": "🔍 Explain a prediction", "sr": "🔍 Objašnjenje predviđanja"},
    "tab_search": {"en": "🐝 Search", "sr": "🐝 Pretraga"},
    "tab_data": {"en": "🗂 Data", "sr": "🗂 Podaci"},
    "tab_results": {"en": "📚 Results", "sr": "📚 Rezultati"},
    # formulas tab
    "no_formulas": {"en": "This configuration does not use formulas.", "sr": "Ova konfiguracija ne koristi formule."},
    "label": {"en": "Label", "sr": "Oznaka"},
    "class": {"en": "Class", "sr": "Klasa"},
    "formulas_title": {
        "en": "One logical function per group (final split: {split})",
        "sr": "Jedna logička funkcija po grupi (završna podela: {split})",
    },
    "per_class_title": {
        "en": "One logical function per group, for each class (one class against the rest)",
        "sr": "Jedna logička funkcija po grupi za svaku klasu (jedna klasa protiv ostalih)",
    },
    "col_formula": {"en": "statement", "sr": "iskaz"},
    "col_logic": {"en": "logical function φ", "sr": "logička funkcija φ"},
    "col_gbp": {"en": "GBP φ⊗", "sr": "GBP φ⊗"},
    "col_legend": {"en": "where", "sr": "gde je"},
    "col_coef": {"en": "weight", "sr": "težina"},
    "formulas_caption": {
        "en": "Each statement is a logical function of the group's primary attributes, written with the letters "
        "a, b, c… explained in the last column. Its generalized Boolean polynomial φ⊗ gives every row a degree of "
        "truth in [0, 1]. The weight (standardised, from the linear model) says how the prediction moves when the "
        "statement holds more strongly.",
        "sr": "Svaki iskaz je logička funkcija primarnih atributa grupe, zapisana slovima a, b, c… objašnjenim u "
        "poslednjoj koloni. Njen generalizovani Bulov polinom φ⊗ daje svakom redu stepen istinitosti u [0, 1]. "
        "Težina (standardizovana, iz linearnog modela) kaže kako se predviđanje menja kada iskaz važi jače.",
    },
    "stability": {"en": "Stability: the formulas of every split", "sr": "Stabilnost: formule svake podele"},
    "editor": {"en": "✏️ Edit the formulas yourself", "sr": "✏️ Sami izmenite formule"},
    "editor_text": {
        "en": "Pick the attributes that must be high (a) and those that must not (¬a) in each group, then evaluate.",
        "sr": "Izaberite atribute koji treba da budu visoki (a) i one koji ne smeju biti (¬a) u svakoj grupi, pa "
        "ocenite.",
    },
    "choose": {"en": "Choose attributes", "sr": "Izaberite atribute"},
    "is_high": {"en": "is high (a)", "sr": "je visoko (a)"},
    "is_not_high": {"en": "is NOT high (¬a)", "sr": "NIJE visoko (¬a)"},
    "evaluate_mine": {"en": "Evaluate my formulas", "sr": "Oceni moje formule"},
    "back_auto": {"en": "Back to automatic formulas", "sr": "Nazad na automatske formule"},
    # performance tab
    "metrics_split": {"en": "Metrics per split", "sr": "Metrike po podeli"},
    "actual": {"en": "actual", "sr": "stvarno"},
    "iba_model": {"en": "IBA model", "sr": "IBA model"},
    "naive": {"en": "naive", "sr": "naivna prognoza"},
    "row_time": {"en": "row (time order)", "sr": "red (vremenski redosled)"},
    "calibration": {
        "en": "**Calibration**: predicted probability against how often it happened",
        "sr": "**Kalibracija**: predviđena verovatnoća prema tome koliko često se desilo",
    },
    "confusion": {
        "en": "**Confusion matrix** (rows: true class, share of each row)",
        "sr": "**Matrica konfuzije** (redovi: stvarna klasa, udeo svakog reda)",
    },
    "per_label": {"en": "**Per label** (all test rows)", "sr": "**Po oznaci** (svi test redovi)"},
    "bench_title": {
        "en": "Compare with other models (same splits)",
        "sr": "Poređenje sa drugim modelima (iste podele)",
    },
    "bench_text": {
        "en": "The comparison models see every variable of the selected groups (with the same transformations) "
        "instead of formulas.",
        "sr": "Modeli za poređenje vide svaku promenljivu izabranih grupa (sa istim transformacijama) umesto formula.",
    },
    "bench_pick": {"en": "Models", "sr": "Modeli"},
    "bench_run": {"en": "Run the comparison", "sr": "Pokreni poređenje"},
    "this_config": {"en": "IBA (this set-up)", "sr": "IBA (ova konfiguracija)"},
    # explain tab
    "explain_na": {
        "en": "Explanations need IBA formulas with the linear model on top.",
        "sr": "Objašnjenja traže IBA formule sa linearnim modelom iznad.",
    },
    "test_row": {"en": "Test row of the final split", "sr": "Test red završne podele"},
    "row_line": {
        "en": "Row **{r}** · actual: **{y}** · predicted: **{p}**",
        "sr": "Red **{r}** · stvarno: **{y}** · predviđeno: **{p}**",
    },
    "col_literals": {"en": "attribute values", "sr": "vrednosti atributa"},
    "col_value": {"en": "φ⊗ (degree of truth)", "sr": "φ⊗ (stepen istinitosti)"},
    "col_contrib": {"en": "contribution", "sr": "doprinos"},
    "contrib_axis": {
        "en": "contribution to the prediction (standardised)",
        "sr": "doprinos predviđanju (standardizovan)",
    },
    "explain_caption": {
        "en": "a = the primary attribute 'x is high' ({scaler}); ¬a = 1 − a. The value of a group's statement is its "
        "GBP φ⊗ with ⊗ = {tnorm}. Contribution = weight × standardised φ⊗ (linear model).",
        "sr": "a = primarni atribut 'x je visoko' ({scaler}); ¬a = 1 − a. Vrednost iskaza grupe je njen GBP φ⊗ sa "
        "⊗ = {tnorm}. Doprinos = težina × standardizovano φ⊗ (linearni model).",
    },
    "explain_class": {"en": "Explain the score of class", "sr": "Objasni ocenu klase"},
    # search tab
    "no_search": {
        "en": "No search in this set-up. Choose the bee colony in step 4 to search formulas.",
        "sr": "U ovoj konfiguraciji nema pretrage. Izaberite algoritam pretrage u koraku 4.",
    },
    "search_axis": {
        "en": "inner-fold loss (lower is better)",
        "sr": "gubitak na unutrašnjim podelama (manje je bolje)",
    },
    "evaluated": {"en": "formulas evaluated", "sr": "ocenjenih formula"},
    "start_formula": {"en": "starting formula", "sr": "početna formula"},
    "start_fitness": {"en": "start fitness", "sr": "početna ocena"},
    "best_fitness": {"en": "best fitness", "sr": "najbolja ocena"},
    # data tab
    "groups_title": {"en": "Groups", "sr": "Grupe"},
    "variables": {"en": "variables", "sr": "promenljive"},
    "meaning": {"en": "meaning", "sr": "značenje"},
    "first_rows": {"en": "First rows", "sr": "Prvi redovi"},
    "prototypes": {
        "en": "What the embedding prototypes look like",
        "sr": "Kako izgledaju prototipovi vektorskih reprezentacija",
    },
    "prototypes_text": {
        "en": "Training rows of the final split most similar to each prototype, summarised by their tabular variables "
        "(prototype k is the attribute 'like_prototype_k' in the formulas).",
        "sr": "Redovi za učenje završne podele najsličniji svakom prototipu, opisani tabelarnim promenljivama "
        "(prototip k je atribut 'like_prototype_k' u formulama).",
    },
    # results tab
    "results_text": {
        "en": "The experiments behind these results are described in the README; every number comes from the result "
        "files in docs/results.",
        "sr": "Eksperimenti iza ovih rezultata opisani su u README; svaki broj potiče iz fajlova u docs/results.",
    },
    "full_report": {
        "en": "Full report of one experiment (English)",
        "sr": "Pun izveštaj jednog eksperimenta (engleski)",
    },
    "footer": {
        "en": "Datasets: {names}. Source: github.com/aleksa-r/ibalab",
        "sr": "Skupovi podataka: {names}. Izvor: github.com/aleksa-r/ibalab",
    },
}

TASK_KIND = {
    "regression": {"en": "regression", "sr": "regresija"},
    "binary": {"en": "binary", "sr": "binarni"},
    "multiclass": {"en": "multiclass", "sr": "višeklasni"},
    "anomaly": {"en": "anomaly", "sr": "anomalija"},
    "multilabel": {"en": "multilabel", "sr": "više oznaka"},
}

DATASETS = {  # source: (name, tasks)
    "occupancy": ({"en": "Office occupancy (buildings)", "sr": "Zauzetost kancelarije (zgrade)"}, ["binary"]),
    "jena": ({"en": "Jena weather station", "sr": "Meteorološka stanica Jena"}, ["binary", "regression"]),
    "ett": (
        {"en": "Electricity transformer (energy)", "sr": "Električni transformator (energetika)"},
        ["regression", "binary"],
    ),
    "skab": ({"en": "Water pump testbed (industry)", "sr": "Probni sistem pumpe (industrija)"}, ["anomaly"]),
    "crop": ({"en": "Crop recommendation (agriculture)", "sr": "Preporuka useva (poljoprivreda)"}, ["multiclass"]),
    "skippd": (
        {"en": "Solar power + sky images (multimodal)", "sr": "Solarna snaga + slike neba (multimodalno)"},
        ["regression"],
    ),
    "dsads": (
        {
            "en": "Sport activities from body sensors (multimodal)",
            "sr": "Sportske aktivnosti iz senzora (multimodalno)",
        },
        ["multiclass"],
    ),
    "stocknet": (
        {"en": "Stocks + tweets (finance, text)", "sr": "Akcije + tvitovi (finansije, tekst)"},
        ["binary", "regression"],
    ),
    "ett2": (
        {
            "en": "Electricity transformer 2 (energy, second dataset)",
            "sr": "Električni transformator 2 (energetika, drugi skup)",
        },
        ["regression", "binary"],
    ),
    "beijing": (
        {"en": "Beijing weather (second weather dataset)", "sr": "Vreme u Pekingu (drugi meteorološki skup)"},
        ["binary", "regression"],
    ),
    "smd": (
        {"en": "Server machine metrics (second anomaly dataset)", "sr": "Metrike servera (drugi skup anomalija)"},
        ["anomaly"],
    ),
    "psm": (
        {
            "en": "Pooled server metrics, eBay (third anomaly dataset)",
            "sr": "Metrike servera, eBay (treći skup anomalija)",
        },
        ["anomaly"],
    ),
    "appliances": (
        {
            "en": "Household appliances energy (second buildings dataset)",
            "sr": "Potrošnja uređaja u kući (drugi skup zgrada)",
        },
        ["regression", "binary"],
    ),
    "drybean": (
        {"en": "Dry bean varieties (second agriculture dataset)", "sr": "Sorte pasulja (drugi poljoprivredni skup)"},
        ["multiclass"],
    ),
    "emotions": ({"en": "Emotions in music (multilabel)", "sr": "Emocije u muzici (više oznaka)"}, ["multilabel"]),
    "yeast": ({"en": "Yeast gene functions (multilabel)", "sr": "Funkcije gena kvasca (više oznaka)"}, ["multilabel"]),
}

TASK_TEXT = {
    ("jena", "binary"): {"en": "frost within the next 24 h", "sr": "mraz u narednih 24 h"},
    ("jena", "regression"): {"en": "temperature change over the next 6 h", "sr": "promena temperature u narednih 6 h"},
    ("ett", "regression"): {
        "en": "oil-temperature change over the next 6 h",
        "sr": "promena temperature ulja u narednih 6 h",
    },
    ("ett", "binary"): {
        "en": "large rise of the oil temperature (top fifth)",
        "sr": "veliki rast temperature ulja (gornja petina)",
    },
    ("occupancy", "binary"): {"en": "is the room occupied?", "sr": "da li je prostorija zauzeta?"},
    ("skab", "anomaly"): {"en": "is the pump in an anomalous state?", "sr": "da li je pumpa u anomalnom stanju?"},
    ("crop", "multiclass"): {"en": "which of 22 crops suits the field", "sr": "koji od 22 useva odgovara parceli"},
    ("skippd", "regression"): {"en": "PV power 15 minutes ahead", "sr": "snaga solarnih panela 15 minuta unapred"},
    ("dsads", "multiclass"): {"en": "which of 19 activities", "sr": "koja od 19 aktivnosti"},
    ("stocknet", "binary"): {"en": "does the stock close higher tomorrow?", "sr": "da li akcija sutra zatvara više?"},
    ("stocknet", "regression"): {"en": "size of tomorrow's move", "sr": "veličina sutrašnje promene"},
    ("ett2", "regression"): {
        "en": "oil-temperature change over the next 6 h",
        "sr": "promena temperature ulja u narednih 6 h",
    },
    ("ett2", "binary"): {
        "en": "large rise of the oil temperature (top fifth)",
        "sr": "veliki rast temperature ulja (gornja petina)",
    },
    ("beijing", "binary"): {"en": "frost within the next 24 h", "sr": "mraz u narednih 24 h"},
    ("beijing", "regression"): {
        "en": "temperature change over the next 6 h",
        "sr": "promena temperature u narednih 6 h",
    },
    ("smd", "anomaly"): {"en": "is the server in an anomalous state?", "sr": "da li je server u anomalnom stanju?"},
    ("psm", "anomaly"): {"en": "are the servers in an anomalous state?", "sr": "da li su serveri u anomalnom stanju?"},
    ("appliances", "regression"): {
        "en": "change in appliance energy over the next hour",
        "sr": "promena potrošnje uređaja u narednom satu",
    },
    ("appliances", "binary"): {
        "en": "large rise in appliance energy (top fifth)",
        "sr": "veliki rast potrošnje uređaja (gornja petina)",
    },
    ("drybean", "multiclass"): {"en": "which of 7 bean varieties", "sr": "koja od 7 sorti pasulja"},
    ("emotions", "multilabel"): {
        "en": "which of 6 emotions a song carries (several)",
        "sr": "koje od 6 emocija pesma nosi (više njih)",
    },
    ("yeast", "multilabel"): {
        "en": "which of 14 gene functions (several)",
        "sr": "koje od 14 funkcija gena (više njih)",
    },
}

# --------------------------------------------------------------------------------------------- long explanations
GUIDE: dict[str, dict[str, str]] = {
    "overview": {
        "en": r"""
**What this app does.** It builds a prediction model whose inputs are a few *logical statements* about groups of
variables, for example *"vapour pressure deficit is high AND wind speed is NOT high"*. Each statement holds to a
degree between 0 and 1 for every row of data, computed with **Interpolative Boolean Algebra (IBA)**, a real-valued
realisation of Boolean algebra that keeps all of its laws (Radojević, 2000, 2008). A linear model then weighs the
statements. The model can be read: one statement per group, one weight per statement.

**How to use it.** Work through the five steps in the sidebar, top to bottom. Each step has an ℹ️ button that explains
its options; this tab explains the whole method. The tabs show the statements (*Formulas*), how well they predict
(*Performance*), why one row got its prediction (*Explain*), the formula search (*Search*), the data (*Data*) and the
results of the experiments behind the defaults (*Results*). The set-up can be downloaded as a YAML file and run again
from the command line.
""",
        "sr": r"""
**Šta aplikacija radi.** Gradi model predviđanja čiji su ulazi nekoliko *logičkih iskaza* o grupama promenljivih, na
primer *"deficit pritiska vodene pare je visok I brzina vetra NIJE visoka"*. Svaki iskaz važi u nekom stepenu između 0
i 1 za svaki red podataka, a stepen se računa **interpolativnom Bulovom algebrom (IBA)**, realnovrednosnom
realizacijom Bulove algebre koja čuva sve njene zakone (Radojević, 2000, 2008). Linearni model zatim ponderiše iskaze.
Model je čitljiv: jedan iskaz po grupi, jedna težina po iskazu.

**Kako se koristi.** Prođite kroz pet koraka u bočnom meniju, odozgo nadole. Svaki korak ima dugme ℹ️ koje objašnjava
njegove opcije; ova kartica objašnjava ceo metod. Kartice prikazuju iskaze (*Formule*), koliko dobro predviđaju
(*Uspešnost*), zašto je jedan red dobio svoje predviđanje (*Objašnjenje*), pretragu formula (*Pretraga*), podatke
(*Podaci*) i rezultate eksperimenata iza podrazumevanih vrednosti (*Rezultati*). Konfiguracija se može preuzeti kao YAML
fajl i ponovo pokrenuti iz komandne linije.
""",
    },
    "iba": {
        "en": r"""
**Interpolative Boolean Algebra in brief** (Radojević's notation).

* $\Omega=\{a_1,\dots,a_n\}$ is a finite set of **primary attributes**; $BA(\Omega)$ is the Boolean algebra they
  generate. Here a primary attribute is a graded statement about one variable, *"$x_i$ is high"*, with a value
  $a_i(x)\in[0,1]$ for every row $x$.
* Every element $\varphi\in BA(\Omega)$ is a disjunction of **atoms**
  $\alpha(S)=\bigwedge_{a_i\in S}a_i\wedge\bigwedge_{a_j\in\Omega\setminus S}\neg a_j$, $S\subseteq\Omega$; which
  atoms it contains is its **structure** $\sigma_\varphi(S)\in\{0,1\}$. The structure is value-independent, so all
  Boolean laws hold for any values in $[0,1]$.
* Values are computed with the **generalized Boolean polynomial** (GBP), shown below, where $\otimes$ is a
  **generalized product** (a t-norm that keeps every atom non-negative). The ordinary product $a\otimes b=a\,b$ treats
  attributes as independent; $a\otimes b=\min(a,b)$ suits attributes that measure the same quantity.

$$\varphi^{\otimes}(x)=\sum_{S\subseteq\Omega}\sigma_\varphi(S)\,\alpha^{\otimes}(S)(x),\qquad\alpha^{\otimes}(S)(x)=\sum_{K\subseteq\Omega\setminus S}(-1)^{|K|}\bigotimes_{a_i\in S\cup K}a_i(x)$$

* In practice: $(\varphi\wedge\psi)^{\otimes}=\varphi^{\otimes}\otimes\psi^{\otimes}$,
  $(\neg\varphi)^{\otimes}=1-\varphi^{\otimes}$ and
  $(\varphi\vee\psi)^{\otimes}=\varphi^{\otimes}+\psi^{\otimes}-(\varphi\wedge\psi)^{\otimes}$, so for example
  $(a\wedge\neg b)^{\otimes}=a-a\otimes b$, and with the product this is $a(1-b)$.

**What ibalab builds on top.** The variables are arranged in groups $G_1,\dots,G_m$, each with its own attributes
$\Omega_k$. For every group the method chooses one logical function $\varphi_k\in BA(\Omega_k)$ of a simple, readable
form: a conjunction of a few **literals** (an attribute $a$ or its negation $\neg a$). Its GBP under the product

$$\varphi_k^{\otimes}(x)=\prod_{a\in A_k}a(x)\prod_{b\in N_k}\bigl(1-b(x)\bigr)$$

is one input of the model, for asserted attributes $A_k$ and negated attributes $N_k$. The model is a
**logical aggregation** of the statements, $\hat y=w_0+\sum_k w_k\,\varphi_k^{\otimes}(x)$ (a logistic link for
classes). Radojević's logical aggregation uses non-negative weights that sum to 1; here the weights are free and
signed, so a statement can raise or lower the prediction, and a weight that contradicts the meaning of a statement is
visible.
""",
        "sr": r"""
**Interpolativna Bulova algebra ukratko** (Radojevićeva notacija).

* $\Omega=\{a_1,\dots,a_n\}$ je konačan skup **primarnih atributa**; $BA(\Omega)$ je Bulova algebra koju oni
  generišu. Ovde je primarni atribut stepenovani iskaz o jednoj promenljivoj, *"$x_i$ je visoko"*, sa vrednošću
  $a_i(x)\in[0,1]$ za svaki red $x$.
* Svaki element $\varphi\in BA(\Omega)$ je disjunkcija **atoma**
  $\alpha(S)=\bigwedge_{a_i\in S}a_i\wedge\bigwedge_{a_j\in\Omega\setminus S}\neg a_j$, $S\subseteq\Omega$; koje
  atome sadrži određuje njegova **struktura** $\sigma_\varphi(S)\in\{0,1\}$. Struktura ne zavisi od vrednosti, pa svi
  Bulovi zakoni važe za bilo koje vrednosti u $[0,1]$.
* Vrednosti se računaju **generalizovanim Bulovim polinomom** (GBP), prikazanim ispod, gde je $\otimes$
  **generalizovani proizvod** (t-norma koja svaki atom drži nenegativnim). Običan proizvod $a\otimes b=a\,b$ tretira
  atribute kao nezavisne; $a\otimes b=\min(a,b)$ odgovara atributima koji mere istu veličinu.

$$\varphi^{\otimes}(x)=\sum_{S\subseteq\Omega}\sigma_\varphi(S)\,\alpha^{\otimes}(S)(x),\qquad\alpha^{\otimes}(S)(x)=\sum_{K\subseteq\Omega\setminus S}(-1)^{|K|}\bigotimes_{a_i\in S\cup K}a_i(x)$$

* U praksi: $(\varphi\wedge\psi)^{\otimes}=\varphi^{\otimes}\otimes\psi^{\otimes}$,
  $(\neg\varphi)^{\otimes}=1-\varphi^{\otimes}$ i
  $(\varphi\vee\psi)^{\otimes}=\varphi^{\otimes}+\psi^{\otimes}-(\varphi\wedge\psi)^{\otimes}$, pa je na primer
  $(a\wedge\neg b)^{\otimes}=a-a\otimes b$, a sa proizvodom to je $a(1-b)$.

**Šta ibalab gradi na tome.** Promenljive su raspoređene u grupe $G_1,\dots,G_m$, svaka sa svojim atributima
$\Omega_k$. Za svaku grupu metod bira jednu logičku funkciju $\varphi_k\in BA(\Omega_k)$ jednostavnog, čitljivog
oblika: konjunkciju nekoliko **literala** (atribut $a$ ili njegova negacija $\neg a$). Njen GBP pod proizvodom

$$\varphi_k^{\otimes}(x)=\prod_{a\in A_k}a(x)\prod_{b\in N_k}\bigl(1-b(x)\bigr)$$

je jedan ulaz modela, za potvrđene atribute $A_k$ i negirane atribute $N_k$. Model je **logička agregacija**
iskaza, $\hat y=w_0+\sum_k w_k\,\varphi_k^{\otimes}(x)$ (sa logističkom vezom za klase). Radojevićeva logička
agregacija koristi nenegativne težine sa zbirom 1; ovde su težine slobodne i sa znakom, pa iskaz može da podigne ili
spusti predviđanje, a težina koja protivreči značenju iskaza je vidljiva.
""",
    },
    "s1": {
        "en": r"""
**Data and task.** Choose a built-in dataset or upload a CSV, and the task:

| task | the model predicts | main metric |
|---|---|---|
| regression | a number | RMSE (lower is better) |
| binary | the probability of a 0/1 event | log loss (lower is better) |
| multiclass | a probability for each of several classes | log loss |
| anomaly | the probability of a rare event | PR-AUC (higher is better) |
| multilabel | a probability for each of several labels that can hold together | mean log loss over labels |

For your own CSV: a **time column** makes the evaluation walk-forward (each test period comes after its training
period); a **group column** (a station, machine or person) keeps its rows together, so the model is tested on groups it
has not seen; **forecast rows ahead** shifts the target into the future and adds its current value as a group of its
own (the honest baseline); a numeric target can be turned into 0/1 by a quantile threshold set on training rows only.
""",
        "sr": r"""
**Podaci i zadatak.** Izaberite jedan od priloženih skupova podataka ili otpremite CSV, i zadatak:

| zadatak | model predviđa | glavna metrika |
|---|---|---|
| regresija | broj | RMSE (manje je bolje) |
| binarni | verovatnoću 0/1 događaja | log-gubitak (manje je bolje) |
| višeklasni | verovatnoću svake od više klasa | log-gubitak |
| anomalija | verovatnoću retkog događaja | PR-AUC (veće je bolje) |
| više oznaka | verovatnoću svake od više oznaka koje mogu važiti zajedno | prosečan log-gubitak po oznakama |

Za vaš CSV: **vremenska kolona** čini evaluaciju vremenski usmerenom (svaki test period dolazi posle perioda učenja);
**kolona grupe** (stanica, mašina ili osoba) drži svoje redove zajedno, pa se model testira na grupama koje nije
video; **predviđanje unapred** pomera cilj u budućnost i dodaje njegovu trenutnu vrednost kao posebnu grupu (pošteno
polazište); numerički cilj može se pretvoriti u 0/1 pragom kvantila određenim samo na redovima za učenje.
""",
    },
    "s2": {
        "en": r"""
**Groups of variables.** A group is a set of variables that describe one thing (temperature, humidity, the motor's
electrical state…). Each group gets **one logical function**, so the groups are what you read in the end.

* **Expert groups** come with each dataset (or from the name prefixes of your CSV).
* **Clustering** builds the groups from the Spearman correlations of the training rows of each split (never the
  test rows): hierarchical clustering, spectral clustering, k-means on the correlation profiles, or VARCLUS. Groups
  larger than *largest group* are split again, because a formula uses only a few literals. A clustered group is named
  after its most central variable (`around_T`).
* **One group** or **every variable its own group** are the two extremes, useful as checks.

**Embeddings** (a learned vector per row, e.g. of a sky image or the day's tweets) mean nothing dimension by
dimension, so they are summarised into a few attributes with a meaning before they enter a formula. **Prototypes**:
k-means finds *k* typical cases among the training embeddings (a clear sky, an overcast sky; in finance a typical
earnings-beat story or a typical downgrade), and *"looks like prototype j"* is the cosine similarity to the j-th one;
the *Data* tab shows the rows closest to each prototype. A **probe** is the out-of-fold prediction of a small model
trained on the embedding; **principal components** are the other option.
""",
        "sr": r"""
**Grupe promenljivih.** Grupa je skup promenljivih koje opisuju jednu stvar (temperaturu, vlažnost, električno stanje
motora…). Svaka grupa dobija **jednu logičku funkciju**, pa su grupe ono što se na kraju čita.

* **Ekspertske grupe** dolaze uz svaki skup podataka (ili iz prefiksa imena kolona vašeg CSV-a).
* **Klasterovanje** gradi grupe iz Spirmanovih korelacija redova za učenje svake podele (nikad test redova):
  hijerarhijsko klasterovanje, spektralno klasterovanje, k-means na profilima korelacija ili VARCLUS. Grupe veće od
  *najveće grupe* ponovo se dele, jer formula koristi samo nekoliko literala. Klasterovana grupa dobija ime po svojoj
  najcentralnijoj promenljivoj (`around_T`).
* **Jedna grupa** ili **svaka promenljiva svoja grupa** su dve krajnosti, korisne kao provera.

**Vektorske reprezentacije** (embeddings: naučeni vektor po redu, npr. slike neba ili dnevnih tvitova) ne znače ništa
dimenzija po dimenziju, pa se pre ulaska u formulu sažimaju u nekoliko atributa sa značenjem. **Prototipovi**:
k-means pronalazi *k* tipičnih slučajeva među reprezentacijama za učenje (vedro nebo, oblačno nebo; u finansijama
tipična vest o boljoj zaradi od očekivane ili tipično smanjenje preporuke), a *"liči na prototip j"* je kosinusna
sličnost sa j-tim; kartica *Podaci* prikazuje redove najbliže svakom prototipu. **Pomoćni model** (probe) daje
predviđanje malog modela naučenog na reprezentaciji (van podele na kojoj uči); treća opcija su **glavne komponente**.
""",
    },
    "s3": {
        "en": r"""
**Transformations.** Each variable can enter as itself (*raw*) and as derived variables: its change over `lag` rows,
its z-score against the last `window` rows, its value `lag` rows ago, its rolling mean or standard deviation, or
$\log(1+x)$. All are computed **causally** (row $t$ uses rows up to $t$ only) and never across a block (an
experiment, a day, a stock), so they cannot leak the future and need no fitting. A derived variable stays in the group
of its variable, so *"temperature has risen"* and *"temperature is high"* are attributes of the same group.

*Choose per group automatically* lets every group pick its recipe (raw, +difference, +z-score, +lag, +rolling std,
+difference+z-score) on inner folds of the training rows; a richer recipe must lower the loss by more than 0.5 %.
""",
        "sr": r"""
**Transformacije.** Svaka promenljiva može ući kao ona sama (*raw*) i kao izvedene promenljive: promena u odnosu na
pre `lag` redova, z-skor u odnosu na poslednjih `window` redova, vrednost pre `lag` redova, klizni prosek ili klizna
standardna devijacija, ili $\log(1+x)$. Sve se računaju **kauzalno** (red $t$ koristi samo redove do $t$) i nikad
preko granice bloka (eksperimenta, dana, akcije), pa ne mogu da propuste budućnost i ne zahtevaju učenje. Izvedena
promenljiva ostaje u grupi svoje promenljive, pa su *"temperatura je porasla"* i *"temperatura je visoka"* atributi
iste grupe.

*Automatski izbor po grupi* pušta svaku grupu da izabere skup transformacija (raw, +razlika, +z-skor, +kašnjenje,
+klizna standardna devijacija, +razlika+z-skor) na unutrašnjim podelama redova za učenje; bogatiji skup mora da smanji
gubitak za više od 0,5 %.
""",
    },
    "s4": {
        "en": r"""
**Attributes and formulas.**

1. **Primary attributes.** Every (derived) variable $x$ becomes the attribute $a$ = *"x is high"*, a value in
   $[0.01, 0.99]$. *Min-max*: linear between the training minimum and maximum. *Rank*: the share of training values
   below $x$, so 0.9 means "higher than 90 % of the training rows"; it is also in $[0.01, 0.99]$, spread evenly, and an
   outlier simply gets the top rank. *"x is about v"* adds a bell-shaped attribute around $v$, the median of $x$ in a
   class (per class for several classes, the event class for a binary task), with the class's robust spread as width;
   it describes a class that sits in a band of a variable ("pH about 6.5").
2. **Literals and formulas.** A literal is $a$ or $\neg a$ (value $1-a$). A group's formula is a conjunction of at most
   *L* literals on different attributes; its value is the GBP with the chosen generalized product (product or
   minimum). *L* can be fixed or grow with the group's size ($\lceil\sqrt n\rceil$ or $1+\lfloor\log_2 n\rfloor$).
3. **Starting formula.** *From training correlations*: per group, the literal most associated with the target
   (Spearman), then more literals while the association grows by at least 2 %. *Random*, *empty* (the search builds
   it) or a stored *language-model prior* are the alternatives.
4. **Search.** A formula set is scored by the loss of the linear model on **inner folds of the training rows**, times
   $(1+\text{penalty}\times\text{literals})$; the budget counts distinct formula sets. The **artificial bee colony**
   (ABC; Karaboga, 2005) changes formulas by single moves (add, drop, negate or swap a literal, switch a group on or
   off); **particle swarm optimisation** (PSO) and **differential evolution** (DE) move a code of the formulas, one
   number in $[-1, 1]$ per attribute, where an attribute with a number of at least 0.5 in size enters its group's
   formula (negated if the number is negative). *Random search* is the control. *Statements per group* = 2 lets the
   search add a second formula to a group, with its own weight.
5. **One formula set per class / label.** For several classes, each class gets its own formulas (that class against
   the rest); for multilabel tasks, each label is a separate binary model on the same splits, or, with *one formula set
   for all labels*, the statements are chosen once for every label and each label gets its own weights.
6. **Log link.** The formula values can enter the model as $\log\varphi^{\otimes}$: a product of literals becomes a sum
   of log-degrees, which a linear model weighs like a naive-Bayes score. Its *floor* bounds what one statement can
   add: $\log\max(\varphi^{\otimes}, \text{floor})$.
7. **Consensus formula.** The formula is chosen on five parts of the training rows, each leaving a fifth out, and keeps
   the literals chosen on at least three: steadier formulas, at five times the search time.
""",
        "sr": r"""
**Atributi i formule.**

1. **Primarni atributi.** Svaka (izvedena) promenljiva $x$ postaje atribut $a$ = *"x je visoko"*, vrednost u
   $[0{,}01, 0{,}99]$. *Min-max*: linearno između minimuma i maksimuma za učenje. *Rang*: udeo vrednosti za učenje
   manjih od $x$, pa 0,9 znači "veće od 90 % redova za učenje"; i on je u $[0{,}01, 0{,}99]$, ravnomerno raspoređen, a
   ekstremna vrednost jednostavno dobija najviši rang. *"x je oko v"* dodaje zvonast atribut oko $v$, medijane od $x$
   u klasi (za svaku klasu kod više klasa, klasa događaja kod binarnog zadatka), sa robusnim rasipanjem klase kao
   širinom; opisuje klasu koja leži u pojasu promenljive ("pH oko 6,5").
2. **Literali i formule.** Literal je $a$ ili $\neg a$ (vrednost $1-a$). Formula grupe je konjunkcija najviše *L*
   literala nad različitim atributima; njena vrednost je GBP sa izabranim generalizovanim proizvodom (proizvod ili
   minimum). *L* može biti fiksno ili rasti sa veličinom grupe ($\lceil\sqrt n\rceil$ ili $1+\lfloor\log_2 n\rfloor$).
3. **Početna formula.** *Iz korelacija na učenju*: za svaku grupu literal najjače povezan sa ciljem (Spirmanova
   korelacija), zatim dodatni literali dok veza raste bar za 2 %. Alternative su *slučajna*, *prazna* (pretraga je
   gradi) ili sačuvana formula koju je *predložio jezički model*.
4. **Pretraga.** Skup formula se ocenjuje gubitkom linearnog modela na **unutrašnjim podelama redova za učenje**,
   pomnoženim sa $(1+\text{kazna}\times\text{broj literala})$; budžet broji različite skupove formula. **Veštačka
   kolonija pčela** (ABC; Karaboga, 2005) menja formule pojedinačnim potezima (dodavanje, uklanjanje, negacija ili
   zamena literala, uključivanje ili isključivanje grupe); **optimizacija rojem čestica** (PSO) i **diferencijalna
   evolucija** (DE) pomeraju kod formula, jedan broj u $[-1, 1]$ po atributu, pri čemu atribut čiji je broj po
   apsolutnoj vrednosti bar 0,5 ulazi u formulu svoje grupe (negiran ako je broj negativan). *Slučajna pretraga* je
   kontrola. *Iskaza po grupi* = 2 dozvoljava pretrazi da grupi doda drugu formulu, sa sopstvenom težinom.
5. **Skup formula po klasi / oznaci.** Kod više klasa svaka klasa dobija svoje formule (ta klasa protiv ostalih); kod
   zadataka sa više oznaka svaka oznaka je poseban binarni model na istim podelama, ili se, sa *jednim skupom formula
   za sve oznake*, iskazi biraju jednom za sve oznake, a svaka oznaka dobija sopstvene težine.
6. **Logaritamska veza.** Vrednosti formula mogu ući u model kao $\log\varphi^{\otimes}$: proizvod literala postaje
   zbir logaritama stepena, koji linearni model ponderiše kao naivni Bajesov klasifikator. Njena *donja granica*
   ograničava koliko jedan iskaz može da doda: $\log\max(\varphi^{\otimes}, \text{granica})$.
7. **Formula konsenzusa.** Formula se bira na pet delova redova za učenje, od kojih svaki izostavlja petinu, i
   zadržava literale izabrane na bar tri: stabilnije formule, uz pet puta dužu pretragu.
""",
    },
    "s5": {
        "en": r"""
**Model and evaluation.**

* **Model on top.** *Linear* is the readable choice: ridge regression for numbers, logistic regression for classes,
  one weight per statement (the logical aggregation above). LightGBM or XGBoost on the same statements usually predict
  a little better but cannot be read as one weight per statement; the isolation forest is an unsupervised anomaly
  score. Their settings (C of the logistic regression; trees, learning rate, leaves or depth) can be set here; in the
  experiments they were tuned on development splits with the same grids as the comparison models (E23). For classes,
  *calibration* rescales the probabilities by one temperature fitted inside the training rows.
* **No leakage, by construction.** Everything that is learned (attribute scaling, groups, transformation choice,
  formulas, search, model) is learned on the training rows of each split only.
* **Development and confirmation.** The final part of the data (*held-out share*: the last part of a time series, the
  last blocks, or a stratified sample of a table; or the dataset's own test set) is kept aside. Set-ups are compared on
  **development splits** of the rest: walk-forward for time series (an expanding training window, with a gap of as
  many rows as the label looks ahead), whole blocks for blocked data, stratified folds for tables. The
  **confirmation** stage trains on all development rows and scores the held-out part once.
* **Inner folds** follow the same rules inside the training rows and are used only by the search and the automatic
  transformation choice.
""",
        "sr": r"""
**Model i evaluacija.**

* **Model iznad formula.** *Linearni* je čitljiv izbor: ridž regresija za brojeve, logistička regresija za klase,
  jedna težina po iskazu (gore opisana logička agregacija). LightGBM ili XGBoost na istim iskazima obično predviđaju
  nešto bolje, ali se ne mogu čitati kao jedna težina po iskazu; izolaciona šuma je nenadgledana ocena anomalije.
  Njihova podešavanja (C logističke regresije; broj stabala, stopa učenja, listovi ili dubina) zadaju se ovde; u
  eksperimentima su podešena na razvojnim podelama sa istim mrežama kao modeli za poređenje (E23). Za klase,
  *kalibracija* preskalira verovatnoće jednom temperaturom procenjenom unutar redova za učenje.
* **Bez curenja informacija, po konstrukciji.** Sve što se uči (skaliranje atributa, grupe, izbor transformacija,
  formule, pretraga, model) uči se samo na redovima za učenje svake podele.
* **Razvoj i potvrda.** Završni deo podataka, **test skup** (*udeo test skupa*: kraj vremenske serije, poslednji
  blokovi ili stratifikovani uzorak tabele; ili test skup koji dolazi uz podatke), čuva se po strani. Konfiguracije
  se porede na **razvojnim podelama** ostatka: kroz vreme za vremenske serije (rastući prozor učenja, sa razmakom od
  onoliko redova koliko oznaka gleda unapred), celi blokovi za blokovske podatke, stratifikovane podele za tabele.
  Faza **potvrde** uči na svim razvojnim redovima i jednom ocenjuje test skup.
* **Unutrašnje podele** slede ista pravila unutar redova za učenje i koriste ih samo pretraga i automatski izbor
  transformacija.
""",
    },
    "reading": {
        "en": r"""
**Reading the results.** *Formulas* lists each group's statement as a sentence, as a logical function
($a\wedge\neg b$) and as its GBP ($a-a\otimes b$), with the weight of the linear model; *Stability* shows whether the
same statements come back in every split. *Explain a prediction* takes one test row and shows each attribute's degree
of truth, each statement's value $\varphi^{\otimes}$ and its contribution (weight × standardised value). *Performance*
compares the set-up with models that see every variable instead of formulas.
""",
        "sr": r"""
**Čitanje rezultata.** *Formule* prikazuje iskaz svake grupe kao rečenicu, kao logičku funkciju ($a\wedge\neg b$) i
kao njen GBP ($a-a\otimes b$), sa težinom linearnog modela; *Stabilnost* pokazuje da li se isti iskazi vraćaju u
svakoj podeli. *Objašnjenje predviđanja* uzima jedan test red i prikazuje stepen istinitosti svakog atributa,
vrednost svakog iskaza $\varphi^{\otimes}$ i njegov doprinos (težina × standardizovana vrednost). *Uspešnost* poredi
konfiguraciju sa modelima koji umesto formula vide svaku promenljivu.
""",
    },
}


def text(key: str, lang: str, **kw) -> str:
    s = UI[key][lang]
    return s.format(**kw) if kw else s
