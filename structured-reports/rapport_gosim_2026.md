# Rapport GOSIM 2026 - Paris

**Global Open Source Innovation Meetup — Agentic AI Summit**
5 et 6 mai 2026 — Paris

Rédigé par Adam Chtourou
Étudiant à OTERIA
Futur stagiaire @ Symbiotic (à partir de juillet 2026)

*Ce rapport a été rédigé avec l'aide d'intelligence artificielle.*

---

## Sommaire

1. [Introduction](#introduction)
2. [Jour 1 — 5 mai 2026](#jour-1--5-mai-2026)
   - [Keynotes du matin](#keynotes-du-matin)
   - [Talks techniques — Main Stage](#talks-techniques--main-stage)
   - [Panel : The Agentic AI Moment](#panel-1--the-agentic-ai-moment)
   - [Eclipse PanEval](#eclipse-paneval--lévaluation-neutre-des-modèles-ia)
   - [Après-midi — Open Stage Data Science](#laprès-midi--open-stage-data-science)
3. [Jour 2 — 6 mai 2026](#jour-2--6-mai-2026)
   - [Keynotes du matin](#keynotes-du-matin-jour-2)
   - [Track Robotique — Founders Café](#track-robotique--founders-café)
   - [AI Agents Learn Invisible Shortcuts](#ai-agents-learn-invisible-shortcuts--quentin-delfosse-google-intrinsic)
4. [Les rencontres](#les-rencontres)
5. [Bilan et perspectives](#bilan-et-perspectives)

---

## Introduction

Le GOSIM (Global Open Source Innovation Meetup) est un sommet international centré sur l'open source, l'IA et les technologies émergentes. L'édition 2026 s'est tenue à Paris sur deux jours, avec un programme réparti sur plusieurs scènes : une Main Stage pour les keynotes et panels, un Founders Café dédié à la robotique open source, et un Open Stage pour les workshops Data Science.

J'y suis allé cette semaine avec un double objectif : suivre les avancées techniques sur l'IA agentique et la robotique, et rencontrer des gens du milieu. Le programme couvrait un spectre large, des GPU kernels NVIDIA aux mains robotiques imprimées en 3D, en passant par la gouvernance de l'IA en Europe et le reinforcement learning symbolique.

Ce rapport couvre les conférences auxquelles j'ai assisté, mes analyses sur chacune, et les rencontres que j'ai retenu pendant ces deux jours.

Disclaimer : le peu de vidéos que j'ai pu enregistrer sont **AMATEURES**, je ne suis ni réalisateur ni vidéaste. Il peut y avoir des bruits de fond/de moi qui tape sur le micro, et le cadrage n'est pas toujours optimal. Mais ça reste en 4k 60fps !!! 

![Le lieu du GOSIM, Paris](../images/Place/20260506_090649.jpg)

---

## Jour 1 — 5 mai 2026

### Keynotes du matin

Le premier jour a commencé par trois keynotes enchaînées sur la Main Stage.

#### Can an AI Mathematician Be More Than Just a Black Box? — Timothy Gowers

La journée s'est ouverte avec Sir Timothy Gowers, médaillé Fields (1998) et professeur au Collège de France. Une ouverture inhabituelle pour un sommet tech : un mathématicien pur qui parle de sa propre obsolescence potentielle, sans détour.

![Gowers - L'équipe de Cambridge et ses axes de recherche](../images/day1/blackbox_AI/IMG_5891.jpg)

Gowers a déroulé la chronologie récente de l'IA en mathématiques. En 2023, les LLMs résolvaient des problèmes de lycée - impressionnant, mais les mathématiciens ne se sentaient pas menacés (hallucinations fréquentes, fragilité aux reformulations). En 2024, AlphaProof + AlphaGeometry de DeepMind ont décroché une médaille d'argent à l'Olympiade Internationale de Mathématiques. On pouvait encore se rassurer : Google avait mobilisé des ressources massives, du RL spécialisé, et chaque problème prenait jusqu'à 3 jours. En 2025, des LLMs standard, sans entraînement spécifique, atteignaient le niveau médaille d'or - en langage naturel, dans le temps imparti aux candidats humains.

Le moment le plus frappant de la conférence : Gowers a décrit une expérience personnelle récente. Il a soumis un problème ouvert (issu d'un preprint arXiv) à un LLM. En deux heures, il a reçu une solution qui modifiait de manière non triviale un papier d'un doctorant du MIT. Il l'a envoyée au doctorant en question, qui a confirmé qu'elle semblait correcte. "Si vous écriviez ça proprement, vous auriez un chapitre solide dans une bonne thèse de doctorat." Un LLM généraliste fait des maths au niveau d'un bon doctorant - et c'est arrivé il y a 2-3 mois.

Mais le cœur de sa conférence n'est pas "les LLMs sont forts en maths". C'est : **même quand ils trouvent la bonne réponse, on ne sait pas pourquoi**. Les chaînes de pensée sautent d'une approche à l'autre sans expliquer les abandons. On ne sait pas si c'est du brute-force search masqué ou du raisonnement structuré. Et quand un LLM semble avoir une idée originale, en creusant, on découvre souvent qu'il suit un pattern déjà dans la littérature - il a juste une connaissance encyclopédique des preuves existantes.

La remarque la plus piquante : la littérature mathématique traditionnelle a exactement le même défaut. Les papiers te donnent la preuve, pas le processus de découverte. Les LLMs ont hérité de cette opacité parce qu'ils ont été entraînés sur ces papiers. Ils n'ont pas eu accès aux conversations de couloir entre mathématiciens, aux intuitions partagées devant un tableau blanc.

Son projet à Cambridge (financé par l'Astera Institute) : construire une plateforme de "proof discovery moves" - décomposer les preuves en étapes de découverte transparentes, pointer-et-cliquer, sans rien taper. L'objectif : créer une base de données de preuves où le *comment* est aussi important que le *quoi*, et entraîner les LLMs dessus plutôt que sur du LaTeX brut. Son équipe travaille aussi sur de nouvelles tactics Lean qui permettent de chercher et formaliser une preuve simultanément (aujourd'hui, Lean est un vérificateur, pas un environnement de pensée).

![Gowers - Plateforme "Motivated Proof Facilitator"](../images/day1/blackbox_AI/IMG_5892.jpg)

Un exposé rare par son honnêteté intellectuelle. Gowers ne défend pas sa discipline par réflexe corporatiste. Il admet que la situation a changé et qu'il ne sait pas ce qui va se passer dans un an. Cette lucidité, venant d'un Fields, a posé le ton de la journée.

#### Data Science Is Not AI — Gaël Varoquaux, Probabl

Gaël Varoquaux, Chief Science Officer chez Probabl mais surtout directeur de recherche INRIA et co-créateur de Scikit-learn, a livré une présentation dense sur la place de la pensée statistique dans l'IA contemporaine.

Son argument principal : même dans des domaines qui semblent déterministes (la preuve de théorèmes, la reconnaissance d'images), l'incertitude est partout. Les modèles de langage fonctionnent parce qu'ils compressent une masse de connaissances dans des représentations continues - et cette compression est par nature avec perte. C'est une propriété, pas un défaut : la compression avec perte favorise la généralisation.

![Gaël Varoquaux - Data Science Is Not AI](../images/day1/statistical_thinking_ai/IMG_5894.jpg)

Le point le plus marquant de sa conférence : la **calibration des LLMs est biaisée géographiquement**. Quand on mesure si un LLM est bien calibré (est-ce qu'il a raison 70% du temps quand il dit être sûr à 70% ?), les résultats sont bien meilleurs pour les cultures occidentales que pour les cultures orientales. La raison est directe : les données d'entraînement sont plus riches et précises pour l'Occident. Son point n'était pas "les LLMs sont biaisés" (ça, tout le monde le dit), mais que **notre outil de mesure de la confiance est lui-même biaisé**, ce qui est un problème méthodologique plus profond.

Il a aussi utilisé l'exemple classique "fruit flies like a banana" pour défendre les LLMs contre une approche purement symbolique : la phrase est valide sous deux interprétations, et aucun système de règles logiques ne peut résoudre cette ambiguïté sans contexte.

![Gaël Varoquaux - Embedding discrete objects, symbols, logic](../images/day1/statistical_thinking_ai/IMG_5893.jpg)

Le projet concret qui sort de cette conférence : **Skore**, une librairie Python centrée sur l'évaluation de modèles avec une interface hub pour non-techniciens. Une direction intéressante dans un écosystème où `sklearn.metrics` reste la référence par défaut. A tester.

#### Open Source Community: Reflections on the Paradigm Shift — Bill Ren, Huawei

Bill Ren, Chief Open Source Liaison Officer chez Huawei et membre du board du CNCF, a donné ce qui était à la fois un manifeste et une analyse de marché.

![Conférence Huawei - Bill Ren sur scène](../images/day1/huawei_conference/20260505_103143.jpg)

Le cadre de sa présentation : quatre dimensions du changement en cours.

**1. Le leadership change.** On passe de "diriger des humains à travers un process" à "orchestrer des agents à travers une intention déclarée". Claude a atteint 80.8% sur SWE-bench avec une seule ligne en langage naturel. Le protocole MCP devient le "USB-C des agents IA".

**2. Le process devient la vérité terrain.** Plus de narration, plus de rapports de status - chaque décision d'un agent est un data point avec intention, raisonnement et résultat, lisible par machine. Le commit git n'est plus un commit de code, c'est un rapport de status, un record de handoff, une piste d'audit.

**3. L'économie se restructure.** La section la plus originale. Ren a présenté ce qu'il appelle la "Payment Granularity Revolution" : chaque réduction de 10x du ticket minimum débloque un marché 100x plus large. Diners Club (1958, ticket minimum 3$) → PayPal/Alipay (1999, ticket 0.03$) → X402/Token (2025, ticket 0.00002$). Les tokens ne sont pas une devise mais une unité de mesure, comme le kilowatt-heure l'était pour l'électricité dans les années 1880. Et le paradoxe de Jevons s'applique : plus l'inférence devient bon marché, plus la consommation totale explose.

![Huawei - Architecture L1-L4](../images/day1/huawei_conference/20260505_104401.jpg)

**4. La communauté "Lights-Out".** L'image est empruntée aux usines automatisées qui tournent dans le noir, sans opérateur humain. Ren l'applique à l'open source : DeepSeek, Qwen 3.0, Gemma - quatre modèles fondation itérés en un mois. Les projets sont des micro-organisations de quelques humains + beaucoup d'agents. Et le code source change de fonction : il n'est plus écrit pour être lu par des humains, mais passé comme contexte pour des modèles.

Il a aussi présenté la stack complète de Huawei en quatre couches (Ascend compute → openEuler/openHarmony OS → MindSpore frameworks → openJiuwen AgentOS), et le concept de "Triple Open-Innovation Loop" entre le chip Ascend 950, DeepSeek-V4, et AtomGit.

Mon analyse : la partie sur les paiements et le paradoxe de Jevons est la contribution la plus originale. La référence à Karpathy (Software 1.0/2.0/3.0) est devenue un passage obligé dans ce genre de conférence. La conclusion "trust is the new infrastructure" sonne bien mais reste creuse sans détails d'implémentation. Et le parallèle Europe/Chine complémentaires, c'est du storytelling diplomatique pour un public parisien.

---

### Talks techniques — Main Stage

#### Fondateur GOSIM / CSDN — L'écosystème agent

Le fondateur du GOSIM, issu de CSDN (la plus grande communauté développeur en Chine, 53 millions de membres), a posé le décor en 4 minutes.

![Fondateur GOSIM sur scène](../images/day1/founder_gosim/20260505_105310.jpg)

Les points clés :
- **AtomCode**, une alternative à Claude Code, a été construit en 28 jours par un seul ingénieur qui a écrit 40 000 lignes de Rust. L'ingénieur ne connaissait pas Rust avant.
- **XiaoHong**, un board de développement à moins de 10$ (ESP32 + LLM, 500ms de latence end-to-end, 26k stars GitHub) pour transformer n'importe quel appareil physique en agent intelligent.
- Le positionnement stratégique : le vrai champ de bataille est la couche d'orchestration (L4). Les standards MCP/A2A/OHAI ne sont pas encore figés - celui qui les écrit gagne l'interopérabilité de cette ère.

Un pitch de fondateur bien rodé, court et punchy. Le choix Rust pour AtomCode est défendable (supply chain alignment, perf near-C pour l'inférence on-device). Le slide mentionne "信创-compliant Cursor alternative", ce qui dit beaucoup sur le vrai marché cible : la souveraineté technologique chinoise, pas l'open source global. Honnête de leur part de l'afficher.

#### Tile Programming for GPUs — Bryce Adelstein Lelbach, NVIDIA

C'est la conférence la plus technique du Jour 1, et une des plus excitantes si on travaille à l'intersection du GPU computing et de l'IA.

![NVIDIA CuTile - Bryce Adelstein Lelbach](../images/day1/nvidia_tiles/20260505_110537.jpg)

Le problème que CuTile résout : chaque nouvelle génération de GPU NVIDIA (Volta → Ampere → Hopper → Blackwell) cassait les kernels optimisés à la main. Les équipes devaient maintenir des bases de code différentes par architecture. Les formats, précisions, largeurs et mappings des Tensor Cores changeaient à chaque génération.

**CuTile propose un modèle intermédiaire** entre SIMT (programmation au niveau du thread, contrôle total mais fragile) et le modèle grid (librairies haut niveau comme CuBLAS). Dans le modèle Tile :
- L'unité d'exécution est un **bloc logique**, pas un thread
- L'unité de données est un **tableau** (tile array), pas un scalaire
- Le programmeur partitionne le travail et les données, le **système** choisit le mapping, le layout mémoire, et la stratégie de compute pour chaque architecture

L'analogie NumPy est honnête : si tu sais utiliser NumPy, tu sais utiliser CuTile Python. La décision de donner une sémantique de valeur aux tiles (comme des `int`, pas des arrays copiables) est un vrai choix de design qui permet au compilateur de faire de la fusion et du pipelining automatique.

![CuTile - FlashAttention portabilité cross-architecture](../images/day1/nvidia_tiles/20260505_111037.jpg)

Les résultats présentés : les kernels FlashAttention portés en CuTile Python donnent des performances compétitives sur B200, GB300, RTX 5090, DGX Spark, H100 et A100 - **zéro changement de code, zéro tuning manuel par architecture**. Un cas concret : TurboQuant CuTile, une implémentation speed-of-light du paper de Google, développée en 9 jours par une étudiante de première année de licence.

Le détail qui interpelle : le Tile Gym, la librairie open source de kernels CuTile, est "développée en grande partie par des agents". Si NVIDIA commence à utiliser des agents IA pour écrire des kernels GPU de haut niveau, ça change le récit sur qui écrit du code GPU demain.

CuTile C++ arrive dans NVCC en CUDA 13.3. Et ils expérimentent avec Tile en Rust pour écrire des kernels CUDA memory-safe - un projet de recherche open source, pas un produit officiel.

Ce qui manquait : peu de détail sur les cas d'échec. Quand est-ce que l'autotuning de Tiler ne converge pas vers le speed-of-light ? Quel est le debugging story quand un kernel Tile produit des résultats incorrects ?

PS: Certaines slides étaient TERRIFIANTES d'un point de vue lisibilité/complexité (bien que intéressantes). Mado n'aurait pas été fière de NVIDIA !! Voila un petit aperçu : 

![Slide CuTile 2](../images/day1/nvidia_tiles/20260505_111608.jpg)

![Slide CuTile 3](../images/day1/nvidia_tiles/20260505_110920.jpg)

---

### Panel 1 : The Agentic AI Moment

![Panel 1 - The Agentic AI Moment](../images/day1/panel1/20260505_112703.jpg)

Le premier panel de la journée réunissait plusieurs intervenants pour discuter du passage des modèles aux systèmes intelligents. Parmi les panélistes : **Mo Sadek**, Technical Director chez Alice.io, ex-sécu venu de San Francisco. Je n'ai pas enregistré ce panel, mais le thème central était la transition des LLMs comme outils isolés vers des systèmes agentiques capables d'orchestrer des workflows complexes de manière autonome. C'est aussi pendant ce panel que j'ai repéré Mo Sadek pour la première fois - j'irai le rencontrer plus tard dans la journée (voir la [section Rencontres](#mo-sadek--technical-director--aliceio)).

---

### Eclipse PanEval — L'évaluation neutre des modèles IA

Michael Berns, Head of AI à l'Eclipse Foundation, a présenté PanEval, un framework open source d'évaluation des modèles fondation.

![Eclipse PanEval](../images/day1/benchmark_eclipse/20260505_145603.jpg)

Le contexte réglementaire : les obligations GPAI (General Purpose AI) de l'AI Act européen sont entrées en vigueur, avec bientôt le Cyber Resilience Act. PanEval se positionne comme un outil unifié pour répondre à ces exigences - évaluation de la performance, la sécurité, la robustesse et les biais.

Le move stratégique intéressant : PanEval est issu de FlagEval (un projet chinois) contribué à l'Eclipse Foundation début 2025. Construire avec des partenaires chinois *avant* que les normes soient figées, plutôt qu'après, c'est une approche non triviale pour contourner la fragmentation géopolitique.

Le framework couvre 42 tâches d'évaluation pour l'Article 15 de l'AI Act (précision, robustesse, cybersécurité), sous licence CC0. Mais la conférence reste dans le registre "voilà pourquoi on construit ça" plutôt que "voilà ce qu'on a mesuré". Pas de chiffres sur des évaluations réelles, pas de comparaison avec MLCommons ou HELM. Et la question du goodharting (un modèle qui overfit les benchmarks de compliance sans être safe) n'est pas adressée.

Pour la cybersécurité, c'est l'axe encore ouvert où il y a de la place pour contribuer des benchmarks offensifs sérieux.

---

### L'après-midi — Open Stage Data Science

L'après-midi du Jour 1, j'ai basculé sur l'Open Stage pour suivre les talks Data Science. Plusieurs présentations se sont enchaînées autour de l'écosystème Python scientifique et de son accélération GPU :

- **Python Array API dans scikit-learn** (Stefanie Senger & Olivier Grisel, Probabl) - l'adoption d'une API array standard pour rendre scikit-learn agnostique au backend (NumPy, CuPy, PyTorch)
- **Python on GPUs** (Andy Terrel, NVIDIA) - CUDA Python et l'accélération ML
- **Accelerating scikit-learn with GPUs** (Tim Head, NVIDIA) - CuML et l'intégration GPU dans scikit-learn
- **SciPy's Support for GPUs, PyTorch et CuPy** (Evgeni Burovski, Quansight)
- **Skore** (Marie Sacksick & Fabien Pesquerel, Probabl) - la librairie d'évaluation de modèles mentionnée par Yarin Gal
- **Notebook.Link** (Sylvain Corlay, QuantStack) - exécution de notebooks dans le navigateur

Ces talks formaient un bloc cohérent : l'écosystème Python scientifique classique (scikit-learn, SciPy, NumPy) est en train de se moderniser pour le GPU, et Probabl (la boîte de Yarin Gal et Gaël Varoquaux) est au centre de cet effort. Je n'ai pas enregistré ces présentations car l'attention était plus diffuse en fin de journée, mais le fil conducteur est clair : rendre l'accélération GPU transparente pour les data scientists qui travaillent avec des outils classiques.

**Frustration du jour** : j'ai raté tout un bloc de conférences entre 10h20 et 12h40 sur l'Open Stage (pendant que j'étais sur la Main Stage), dont le training handbook de Hugging Face par Nouamane Tazi et la présentation de Pleias sur les données synthétiques. Deux sujets qui m'intéressaient beaucoup.

---

## Jour 2 — 6 mai 2026

### Keynotes du matin (Jour 2)

#### Symposium : Embracing the Ecosystem — Niko Matsakis, Amazon

>  [Vidéo de la conférence (filmée par mes soins)](https://www.youtube.com/watch?v=TPlIs24jPMg)

Niko Matsakis, l'un des lead designers de Rust (il a littéralement conçu le borrow checker), Senior Principal Engineer chez Amazon, a ouvert le Jour 2 avec une présentation sur **Symposium** - un ensemble d'extensions au toolchain Rust pour le rendre plus utilisable par les agents.

![Niko Matsakis - Symposium](../images/day2/symposium_niko_matsakis/20260506_095842.jpg)

(Oui sa tête est marrante sur la photo)

Le problème qu'il identifie est précis et vrai. Le knowledge cutoff des LLMs, appliqué à un écosystème de packages qui bouge vite (crates.io en l'occurrence), crée une asymétrie invisible mais coûteuse. Exemple concret : il demande à Claude de créer un projet avec Toasty, une librairie Rust sortie en avril 2026. Claude trouve la librairie (en cherchant sur internet, ce qui a pris un temps considérable et beaucoup de tokens), mais utilise la version 0.3 alors que la version courante est 0.5. Et il génère du code en Rust 2021 alors qu'on est en Rust 2024.

Le problème plus profond : personne n'a demandé aux auteurs du compilateur Rust quel code générer. Les bonnes pratiques sont entièrement à la merci des fournisseurs centralisés (Anthropic, OpenAI) et de la qualité de leurs données d'entraînement.

**La solution Symposium** : laisser les auteurs de crates fournir des skills contextuels directement dans leurs packages. Quand tu ajoutes une dépendance Toasty à ton projet, Symposium détecte ça et injecte automatiquement le skill fourni par les auteurs de Toasty dans le contexte de ton agent. C'est du RAG décentralisé - au lieu d'un modèle central qui essaie de tout savoir, les experts distribués injectent leur connaissance au moment pertinent.

L'angle contre-intuitif mais élégant : les bons messages d'erreur de Rust, conçus pour les humains, se révèlent être exactement le format de feedback dont un agent a besoin pour corriger son code itérativement. C'est une propriété émergente que personne n'avait prévue.

Matsakis a aussi mentionné la citation de Greg Brockman (co-fondateur d'OpenAI) : "Rust is the perfect language for agents." Et son propre résumé : "Coding is free, and maintenance is not." Quand la phase de construction est déléguée aux agents, le choix du langage se déplace vers la maintenabilité long terme - et c'est là que Rust brille.

Ce qui reste ouvert (et qui saute aux yeux dans mon domaine) : si n'importe quel auteur de crate peut injecter un skill dans le contexte de ton agent, c'est une surface d'attaque directe. Un crate malveillant peut crafter une skill qui modifie le comportement de l'agent. Matsakis le sait sans doute, mais c'est absent de la conférence.

#### From ChatGPT to OpenClaw — Yonghua Lin, VP & Chief Engineer, BAAI

Yonghua Lin a présenté la transition de la compétition IA : des modèles vers l'infrastructure de calcul.

Sa thèse : l'avenir de l'IA dépend moins des architectures de modèles que de la capacité à les exécuter partout, à coût réduit. La phase ChatGPT (compétition sur les modèles) cède la place à la phase OpenClaw (compétition sur l'infrastructure compute).

La démonstration passe par **DeepSeek V4** comme stress test du compute ouvert : contexte long d'1 million de tokens, architecture MoE, IA agentique - tout ça requiert des techniques nouvelles (attention hybride, KV cache hétérogène, FP4/FP8) et une portabilité cross-chip qui n'existe pas encore.

Les solutions présentées forment une stack complète pour l'"open compute" :
- **FlagOS** : stack unifiée supportant 18 vendors et 32 chips
- **FlagTree/Triton-TLE** : compilateur unifié multi-architectures
- **FlagGems** : 500+ opérateurs portables pour remplacer les opérateurs CUDA-spécifiques
- **KernelGen** : génération automatique d'opérateurs avec des gains jusqu'à 2x sur l'optimisation manuelle
- **FlagRelease** : plateforme "release once, run across chips"

Le message final : une initiative "Global Open Compute" pour mutualiser les ressources et démocratiser l'accès. Ambitieux, et cohérent avec la position du BAAI comme institution chinoise qui pousse l'ouverture.

#### Tabular Foundation Models — Fundamental

![Fundamental - Tabular AI](../images/day2/fundamental_tabular_ai/20260506_103722.jpg)

La présentation la plus *commerciale* du lot. Le speaker, head of growth chez Fundamental, a fait un pitch bien construit autour d'un argument qui tient la route : les LLMs ne sont pas le bon outil pour les données tabulaires.

Les LLMs sont des prédicteurs de tokens entraînés sur du texte. Leur rapport aux nombres est défaillant au niveau architectural (la fameuse erreur "5.8 - 5.11" de ChatGPT). Or l'immense majorité des décisions business critiques (crédit, médical, logistique, pricing) repose sur de la donnée structurée en tables.

L'idée des **tabular foundation models** : pré-entraîner un modèle sur des millions de tables pour apprendre une représentation générale de la structure des données tabulaires, puis l'appliquer à des tâches spécifiques. La référence académique est **TabPFN** (Prior-Fitted Networks, lab de Frank Hutter à Freiburg). Fundamental a développé son propre modèle, **Nexus**, et a levé 255 millions de dollars à une valorisation de 1.4 milliard.

**Gaël Varoquaux** (co-créateur de scikit-learn) est founding advisor, ce qui est le signal de crédibilité le plus fort de la présentation. Mais zéro détail technique sur l'entraînement, les données ou l'architecture. Pour une conférence dans un sommet open source, c'est un peu léger, mais projet très intéressant à suivre.

![Fundamental - Tabular AI](../images/day2/fundamental_tabular_ai/20260506_103939.jpg)

---

### Track Robotique — Founders Café

Le Founders Café du Jour 2 est la track où j'ai passé le plus de temps. Quatre présentations de robotique open source, plus une sur le RL symbolique.

#### LeRobot Humanoïde — Virgile Batto, Hugging Face

![LeRobot Humanoïde](../images/day2/lerobot_humanoide/20260506_105505.jpg)

C'est le genre de présentation qui fait du bien : un projet qui assume son côté low-cost, open source et cassable. Le "Raspberry Pi de la robotique bipède".

Le robot : 70 cm de haut, 12 kg, entre 2000 et 2500 euros. Structure entièrement imprimée en 3D, pièces du commerce, constructible en quelques semaines sans machinerie lourde. Il peut s'accroupir (lent ou rapide), se tenir debout seul, et faire un petit pas de récupération face aux perturbations - une capacité acquise la semaine précédant la conférence.

**L'approche real-to-sim** est la décision technique la plus maligne. Au lieu de modéliser la physique du robot pour que la simulation colle à la réalité (ce qui prend des mois avec des pièces en plastique flexibles), ils font l'inverse : faire bouger le robot en vrai, enregistrer les données avec le format LeRobot Dataset, et régler la simulation pour qu'elle matche la réalité. La courbe de réponse hip-Z en simulation et en réel colle de près.

![LeRobot - Le robot avec son créateur](../images/day2/lerobot_humanoide/20260506_124118.jpg)

Les choix techniques qui ressortent :
- **Optimisation du design par contrôle optimal classique** (pas de deep learning) pour le placement des actionneurs et la réduction de consommation de couple. L'orientation des axes de hanche est optimisée via OCD pour la marche latérale et frontale.
- **Design paramétrique sur OpenSCAD** : tout est adaptable (taille, poids, actionneurs), et l'itération entre phase d'optimisation et robot réel est rapide.
- **Sécurité intégrée** : deux mois d'expériences sim-to-real sans casse (sauf une fois où les deux jambes ont lâché en même temps, réparées le lendemain).

La philosophie du projet tient en une phrase répétée plusieurs fois : "The aim is to break the robot." Si Unitree et Boston Dynamics dominent, c'est parce qu'ils construisent leurs propres robots et osent les casser. LeRobot veut donner cette capacité à la communauté open source, pour le prix d'un bon vélo.

Limites : les actionneurs RoboSwan sont bon marché mais fragiles. Le sim-to-real ne couvre pas encore la flexibilité du corps ou les non-linéarités. Et l'upper body n'est pas encore intégré.

#### SkillFoundry — Charbel Dandjinou, Reflexion Robotics

![SkillFoundry - Architecture](../images/day2/skillfoundry_charbel_dandjinou/20260506_112721.jpg)

Présentation ambitieuse et bien articulée (malgré un anglais parfois hésitant). Dandjinou, CTO et fondateur de Reflexion Robotics, a d'abord fait une revue solide de l'état de l'art des VLA (Vision-Language-Action models) - de Gato à PaLM-E, RT-1/RT-2, OpenVLA, puis π0, GROOT, et les architectures basées sur la génération vidéo.

Le cœur du talk : **SkillFoundry**, une extension d'Eureka (le framework NVIDIA qui utilisait ChatGPT pour générer des fonctions de reward). La différence : là où Eureka ne travaillait que sur la reward, SkillFoundry propose que le même agent de code :
- lance l'entraînement RL
- surveille les logs
- déploie la politique dans le robot (simulation puis réel)
- regarde la vidéo du rollout (point de vue robot + caméra externe)
- décide seul de l'itération suivante

C'est une boucle agentique autonome pour l'acquisition de compétences robotiques. L'agent ne reçoit pas que du feedback scalaire comme Eureka - il reçoit du **feedback de rollout incarné** : la vidéo de ce que le robot a fait, vue de l'intérieur et de l'extérieur.

![SkillFoundry - Boucle autonome](../images/day2/skillfoundry_charbel_dandjinou/20260506_113906.jpg)

Le concept du **Doorman Paradox** est bien trouvé : dans une architecture teacher-student pour le RL, le teacher connaît la position de la porte, mais le student n'a que sa caméra. Si le student s'approche trop, il ne voit plus la poignée. Avec du compute massif (64 GPUs pendant 12h), le student a appris à reculer, trouver la poignée, puis ouvrir la porte. C'est une formulation pédagogique d'un problème connu (distribution shift entre teacher et student).

Le résultat visé : une **librairie de skills** appris par RL (go-to-position, navigation, etc.) orchestrés par un planner multimodal (Claude, par exemple). Le planner peut aussi utiliser un world model comme skill pour simuler les conséquences d'une action avant de l'exécuter. Et une mémoire à long terme (type RAG) stocke toutes les expériences passées.

L'autonomie complète est encore un objectif, pas une réalité opérationnelle. Les démos sont en simulation sur un Unitree, pas en full autonomy réelle. Mais la direction est cohérente.

#### Amazing Hand — Jérémy Laville, Pollen Robotics / Hugging Face

> 🎥 [Vidéo de la conférence (filmée par mes soins)](https://www.youtube.com/watch?v=n0BwXbm9XRE)

La conférence la plus concrète et la plus "maker" du lot.

![Amazing Hand - La main robotique](../images/day2/amazing_hand_hugging_face/20260506_115027.jpg)

Une main robotique à 4 doigts, 8 degrés de liberté, entièrement imprimable en 3D, open source sous Apache 2.0, pour environ **200$**. La plupart des mains robotiques académiques coûtent entre 5k et 50k.

Le choix de l'**under-actuation** est la décision de design la plus intelligente. Plutôt que de contrôler chaque phalange indépendamment (ce qui explose le nombre d'actionneurs), les deux phalanges sont liées par un mécanisme parallèle. Quand les deux moteurs tournent dans le même sens : flexion. En sens opposé : abduction. C'est le genre de compromis que les bons ingénieurs roboticiens font : ne pas singer la main humaine, mais trouver ce qui suffit pour le use case.

Depuis la release GitHub en juillet 2025, le projet a atteint 2000+ stars. Des labos l'utilisent : une université belge a ajouté des capteurs tactiles dans les bouts des doigts, le MIT l'a utilisée pour tester une interface ultrasonique musculaire, et une université chinoise a construit un "robot aux mille mains".

La v2 corrige le principal défaut : les servos à vis sans fin de la v1 n'étaient pas rétro-commandables (impossible de bouger les doigts à la main quand le courant est coupé). Les nouveaux moteurs offrent une rétro-commandabilité complète, plus de couple, plus de vitesse, et moins de backlash. Le prix augmente mais reste raisonnable.

Le lien stratégique : Hugging Face a racheté Pollen Robotics pour avoir du hardware open source à mettre dans les mains de la communauté ML. Une main à 200$ intégrable sur Reachy 2 avec une API Python, c'est le potentiel "Raspberry Pi" de la manipulation robotique.

#### Robotics with Zenoh — Julien Enoch, ZettaScale Technology

![Zenoh - Architecture middleware](../images/day2/robotics_with_zenoh/20260506_140412.jpg)

Une conférence très technique et honnête. Pas de hype, un état des lieux d'un projet middleware réel déployé en production sur des robots et des voitures de course autonomes.

**Zenoh** est un protocole de communication conçu pour la robotique hétérogène. La décision architecturale clé : le protocole peut s'exécuter sur n'importe quelle couche OSI à partir du moment où tu peux envoyer un paquet de bytes. Ça tourne sur serial avec 7 bytes d'overhead ET sur QUIC avec priorité de streams, dans le même modèle de programmation.

Le problème résolu : **DDS sur Wi-Fi est catastrophique**. DDS utilise un protocole de découverte (SPDP/SEDP) qui génère beaucoup de multicast - parfait sur Ethernet, désastreux sur Wi-Fi. Le premier use case de Zenoh a été l'Indy Autonomous Challenge, une compétition de course autonome où les équipes utilisaient ROS dans la voiture mais ne pouvaient pas communiquer avec leur station de monitoring en Wi-Fi. Un bridge DDS-Zenoh a résolu le problème.

Aujourd'hui Zenoh est **Tier 1 dans ROS 2** (la release Kilted Kaiju), maintenu par Open Robotics et ZettaScale. Et **RosZ** va plus loin : une réimplémentation complète du stack ROS en Rust, directement sur Zenoh, sans aucune dépendance host. Juste `cargo build` et ça tourne. Interopérable avec tout l'écosystème ROS via Zenoh.

![Zenoh - Latence RosZ](../images/day2/robotics_with_zenoh/20260506_142259.jpg)

La feature la plus impressionnante : les **messages à mémoire mixte**. Pour un point cloud, tu as des raw data (vecteur de bytes, idéalement en GPU memory) et des métadonnées (CPU memory). Zenoh permet de définir une structure unique qui mélange les deux régions mémoire. Si le subscriber est local, les données restent en shared memory. Si le subscriber est distant, Zenoh copie automatiquement vers un I/O buffer pour la transmission. Transparent pour l'application.

Ce qui manque (et c'est mon angle) : pas un mot sur la sécurité des topics entre robots d'une même flotte. Authentification inter-robots, isolation des key expressions, gestion d'un rover compromis. Un seul nœud compromis qui se déclare liveliness token d'un composant critique pourrait provoquer des réactions en cascade dans toute la flotte.

---

### AI Agents Learn Invisible Shortcuts — Quentin Delfosse, Google Intrinsic

> 🎥 [Vidéo de la conférence (filmée par mes soins)](https://www.youtube.com/watch?v=NoGEsbAzUS8)

C'est, selon moi, la conférence la plus intéressante des deux jours.

Delfosse, chercheur chez Google Intrinsic (la branche robotique industrielle de Google), a fait sa thèse en RL symbolique. Sa démonstration : les agents de deep RL apprennent des corrélations spurieuses plutôt que des relations causales, et nous sommes trompés parce que l'intelligence apparente active nos mécanismes d'anthropomorphisme.

**L'exemple Pong** est parfait parce qu'il est minimal. Trois objets, une tâche triviale. L'agent DQN écrase l'adversaire 21-0. On pense qu'il a appris à renvoyer la balle derrière l'adversaire. En réalité, l'agent ne regarde même pas la balle. Il y a une corrélation de 99% entre la position de la balle et la position du panneau adverse (parce que l'adversaire suit la balle). Comme le panneau adverse est plus grand que la balle, l'agent utilise le panneau comme proxy. Si on cache l'adversaire, l'agent est perdu. Si on gèle l'adversaire quand il n'est pas en train de renvoyer la balle, les performances s'effondrent.

Et ce n'est pas un cas isolé. Avec le framework **HackAtari**, ils ont créé des dizaines de simplifications de jeux Atari. Les humains ont des meilleurs scores sur les versions simplifiées (logique). Les agents IA voient leurs performances s'effondrer. Ce résultat tient sur tous les algorithmes de deep RL testés.

Le parallèle avec la conduite autonome : un agent d'imitation learning entraîné sur des données humaines de conduite avait un match de 99%+ avec les actions humaines. Mais il n'activait jamais les freins en déploiement. Pourquoi ? L'agent avait accès aux feux de freinage de la voiture devant. Il avait compris que quand les feux s'allument, l'humain freine. Mais il avait inversé la causalité : il pensait que freiner *provoque* les feux de freinage, alors que c'est l'inverse. C'est une confusion causale.

**L'effet Clever Hans** est le meilleur moment de la conférence. Hans, un cheval de la fin du 19ème siècle, semblait capable de compter. Les scientifiques ont fini par comprendre qu'il lisait les micro-signaux involontaires des humains qui lui posaient les questions. Le cheval n'était pas stupide - il avait développé une compétence réelle (lire les humains) - mais cette compétence ne généralisait pas à l'absence du signal. C'est exactement ce qui se passe avec un LLM qui performe bien sur des benchmarks mais échoue dès que la distribution change.

La solution proposée : **forcer les agents à opérer avec des concepts humains**. Extraire les objets et leurs propriétés (position, taille, couleur), puis utiliser un LLM pour identifier les relations utiles ("regarde la distance à la balle, pas la position de l'adversaire"). Le résultat : des politiques symboliques (arbres de décision, logique de premier ordre) qui non seulement matchent les performances des réseaux profonds sur les jeux originaux, mais généralisent aux variations - parce qu'elles ont été purgées des corrélations spurieuses.

Sa thèse sur l'attention : dans les réseaux actuels, l'attention arrive trop tard dans le pipeline. On ingère d'abord une masse de données brutes, on les traite, et seulement ensuite on filtre. Le cerveau humain fait l'inverse : 99% des inputs sont jetés très tôt, avant le traitement conscient. L'agent Freeway regarde *tout* l'écran et se fait piéger par une corrélation globale entre deux voitures aux extrémités opposées (même vitesse, directions opposées). Un humain ne "voit" même pas cette corrélation - son système attentionnel l'a filtrée.

La liste d'inductive biases qu'il recommande : object-centricity, hiérarchie, raisonnement relationnel, attention (précoce), causalité, localité et symétrie. C'est un résumé quasi-exhaustif de 20 ans de recherche en IA structurée.

Pour mon domaine (red-teaming) : quand on attaque un LLM ou un agent RL, on cherche précisément ces shortcuts - les corrélations spurieuses que le modèle a apprises. La méthode de Delfosse (générer une politique symbolique, vérifier qu'elle regarde les bons objets) est une forme d'interprétabilité adversariale directement applicable à l'audit d'agents.

---

## Les rencontres

### Mo Sadek — Technical Director @ Alice.io

J'ai eu l'occasion de rencontrer Mo Sadek pendant le GOSIM. Ex-sécu, venu de San Francisco, il a pris le temps de répondre à mes questions sur la carrière en cybersécurité et en tech.

Sa roadmap carrière en trois phases :
- **Phase 1 (4-5 premières années)** : explore tout, bouge, apprends. Lui a bougé 7 fois et a quadruplé sa paye. Phase exploration.
- **Phase 2 (5-10 ans d'après)** : spécialise-toi. Deviens le meilleur dans un domaine. Publie de la recherche, fais-toi connaître dans les events. Tant que tu n'es pas sûr d'être un élément critique, tu n'arrêtes pas.
- **Phase 3** : les gens viennent te chercher. Tu choisis ton job. Il postule nulle part.

Son framework d'évaluation de job, à se poser tous les six mois :
1. Est-ce que j'apprends dans ce taff ?
2. Est-ce que je suis satisfait de ma paye ?
Si la réponse est non sur l'un des deux : change. Sinon, reste 6 mois de plus.

Sur les startups : "C'est simple." Son anecdote : il avait codé un truc, présenté à deux VC. Dix minutes après, ils voulaient le payer pour installer et maintenir ça chez eux. Lui tenait à sa liberté - il leur a filé le code source.

Sur l'IA et la sécu : "On aura besoin d'experts IA et sécu pour guider tout ça. Une 0day est une 0day. Si l'IA en trouve beaucoup en ce moment, c'est que des patterns similaires existent. Mais il faut des gens pour trouver de nouveaux patterns et implémenter de la data, et ça l'IA pourra pas le faire elle-même par définition."

Son conseil réseau : il fait des tools open source (OWASP par exemple) qu'il file gratos aux boîtes avec le code source. Ça lui permet d'avoir son nom connu et des partenariats.

### Niko Matsakis — Lead Designer de Rust, Amazon

Rencontre improbable de fin de journée. Niko Matsakis, le mec qui a conçu le borrow checker de Rust, était seul devant moi pendant la pause. Mon ami Anthony (futur collègue chez Symbiotic et étudiant à OTERIA aussi, je sais pas si vous le connaissez !!) m'a envoyé trois questions à lui poser par message :

1. **Des stickers ?** D'habitude il en a, mais pas cette fois. On était dépités.
2. **Comment rentrer chez AWS en tant qu'ingénieur Rust ?** Faire un stage. Il n'a pas de meilleur conseil, même si c'est dur. En même temps, comment rentrer chez AWS en tant que Rust ingénieur ? C'est déjà dur de trouver des boîtes qui recherchent des Rust ingénieurs.
3. **Est-ce que participer à de l'open source est utile ?** Oui. Ils cherchent beaucoup de gens motivés qui feraient le travail même sans être payés. 

Je lui ai aussi pitché Symbiotic (l'entreprise où je vais faire mon stage). Il ne connaissait pas. Il avait l'air... indifférent. Mais au moins il en a entendu parler.

Anecdote : il partait faire une sieste quand je suis allé le voir.


Ps: J'ai aussi parlé a un des développeur de Minimax, un laboratoire d'IA qui fais des models frontier open-source. Il m'a teasé la sortie du prochain modèle dans quelques semaines, avec quelques détails croustillants. J'ai pas osé prendre son LinkedIn par contre, pas envie de me faire flag par le FBI ou la DGSI...

---

## Bilan et perspectives

### Les fils rouges des deux jours

Trois thèmes traversent ces deux jours de conférences :

**1. L'ère agentique redéfinit qui écrit le code.** Du fondateur GOSIM qui cite un ingénieur ayant écrit 40 000 lignes de Rust sans connaître Rust, à NVIDIA dont le Tile Gym est "développé par des agents", en passant par Matsakis qui résume "coding is free, maintenance is not" - le message est convergent. La question n'est plus "combien d'ingénieurs ?" mais "combien de compute par ingénieur ?", comme le formule Bill Ren.

**2. L'open source en robotique est à un point d'inflexion.** LeRobot (robot bipède à 2500€), Amazing Hand (main robotique à 200$), Zenoh (middleware Tier 1 dans ROS 2), SkillFoundry (boucle autonome d'acquisition de skills) - tous ces projets sont open source, tous sont concrets, et tous ont des communautés actives. Hugging Face est au centre de cet écosystème, avec le rachat de Pollen Robotics.

**3. Les benchmarks et l'évaluation sont le prochain champ de bataille.** Eclipse PanEval pour la compliance AI Act, la critique de la calibration par Yarin Gal, la démonstration par Delfosse que les benchmarks actuels ne capturent pas les shortcuts des agents - tout pointe vers le même constat : nos outils de mesure de l'intelligence artificielle sont eux-mêmes insuffisants.

### Ce que je retiens pour mon parcours

Du côté cybersécurité (mon domaine) :
- Le framework HackAtari de Delfosse est directement applicable au red-teaming d'agents RL. Chercher les corrélations spurieuses est une forme d'interprétabilité adversariale.
- La surface d'attaque de Symposium (injection de skills malveillants via les crates) et de Zenoh (nœud compromis dans une flotte de robots) sont des sujets concrets de recherche.
- L'axe cybersécurité/Article 15 de PanEval est encore ouvert et prêt à recevoir des benchmarks offensifs.

Du côté carrière :
- Le conseil de Mo Sadek (framework 6 mois : j'apprends ? je suis payé correctement ?) est le plus actionnable.
- Celui de Niko Matsakis (stage + contribution open source) confirme la direction.
- Le GOSIM lui-même est une bonne illustration de ce que Mo décrit : se montrer, rencontrer des gens, prouver qu'on sait faire.

- Si le GOSIM revient a Paris l'année prochaine, je referai le déplacement sans hésiter.

### Remerciements

Merci à l'organisation du GOSIM pour l'accès, aux speakers qui ont pris le temps de discuter après leurs talks, à Mo Sadek pour sa disponibilité, et à Niko Matsakis pour avoir retardé sa sieste de cinq minutes.

![Le GOSIM - entrée](../images/Place/20260506_090725.jpg)

---

## Annexes

### Transcriptions complètes

Les transcriptions intégrales des conférences enregistrées, ainsi que les notes et images, sont disponibles dans le dépôt GitHub associé à ce rapport :

> 📂 **[Lien vers le dépôt GitHub]** *(à venir)*

### Vidéos filmées

Trois conférences ont été filmées et mises en ligne :

| Conférence | Speaker | Lien |
|---|---|---|
| AI Agents Learn Invisible Shortcuts | Quentin Delfosse, Google Intrinsic | [YouTube](https://www.youtube.com/watch?v=NoGEsbAzUS8) |
| Symposium: Embracing the Ecosystem | Niko Matsakis, Amazon | [YouTube](https://www.youtube.com/watch?v=TPlIs24jPMg) |
| Amazing Hand | Jérémy Laville, Pollen/HuggingFace | [YouTube](https://www.youtube.com/watch?v=n0BwXbm9XRE) |

---
