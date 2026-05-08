# GOSIM 2026 — Paris 🇫🇷

![Le GOSIM - entrée](images/Place/logo-removebg-preview.png)

**Global Open Source Innovation Meetup**
5 et 6 mai 2026 — Paris

Notes, transcriptions, photos et rapport de conférence du GOSIM 2026.

> Rédigé par **Adam Chtourou** — Étudiant @ OTERIA, futur stagiaire @ Symbiotic

---

## Rapport

Le rapport complet est disponible ici :

**[`structured-reports/rapport_gosim_2026.md`](structured-reports/rapport_gosim_2026.md)**

Il couvre toutes les conférences auxquelles j'ai assisté, mes analyses techniques sur chacune, et les rencontres faites pendant ces deux jours.

*Ce rapport a été rédigé avec l'aide d'intelligence artificielle.*

---

## Vidéos filmées

Trois conférences ont été filmées et mises en ligne sur YouTube :

| Conférence | Speaker | Lien |
|---|---|---|
| AI Agents Learn Invisible Shortcuts | Quentin Delfosse, Google Intrinsic | [▶️ YouTube](https://www.youtube.com/watch?v=NoGEsbAzUS8) |
| Symposium: Embracing the Ecosystem | Niko Matsakis, Amazon | [▶️ YouTube](https://www.youtube.com/watch?v=TPlIs24jPMg) |
| Amazing Hand | Jérémy Laville, Pollen Robotics / Hugging Face | [▶️ YouTube](https://www.youtube.com/watch?v=n0BwXbm9XRE) |

> ⚠️ Les vidéos sont **amateures** — bruits de fond possibles, cadrage approximatif. Mais en 4K 60fps !

---

## Structure du dépôt

```
.
├── structured-reports/
│   └── rapport_gosim_2026.md          # Rapport complet (FR)
│
├── conferences_transcripts/
│   ├── day1/                          # Transcriptions nettoyées — Jour 1
│   │   ├── blackbox_ai.md             #   Timothy Gowers — Can AI Be More Than a Black Box?
│   │   ├── Statistical_thinking_AI.md #   Gaël Varoquaux — Data Science Is Not AI
│   │   ├── Huawei_AI.md               #   Bill Ren — Open Source Community
│   │   ├── founder_gosim.md           #   Fondateur GOSIM/CSDN
│   │   ├── Cuda_Tiles.md              #   Bryce Adelstein Lelbach — CuTile (NVIDIA)
│   │   └── eclipse_benchmark.md       #   Michael Berns — Eclipse PanEval
│   └── day2/                          # Transcriptions nettoyées — Jour 2
│       ├── Symposium_Rust.md          #   Niko Matsakis — Symposium
│       ├── tabular_AI.md              #   Fundamental — Tabular Foundation Models
│       ├── lerobot_humanoide.md        #   Virgile Batto — LeRobot Humanoïde
│       ├── SkillFoundry_Reflexion_Robotics.md  #   Charbel Dandjinou — SkillFoundry
│       ├── amazing_hand.md            #   Jérémy Laville — Amazing Hand
│       ├── ros_zenoh_rust.md          #   Julien Enoch — Robotics with Zenoh
│       └── AI_Agents_learn_shortcuts.md  #   Quentin Delfosse — Invisible Shortcuts
│
├── notes/
│   ├── rencontre_mo.md                # Notes — rencontre avec Mo Sadek (Alice.io)
│   └── rencontre_niko.md              # Notes — rencontre avec Niko Matsakis
│
├── images/
│   ├── day1/                          # Photos des slides et conférences — Jour 1
│   ├── day2/                          # Photos des slides et conférences — Jour 2
│   └── Place/                         # Photos du lieu
│
├── videos/
│   ├── transcriptions/                # Transcriptions brutes Whisper (large-v3)
│   └── transcribe.py                  # Script de transcription (faster-whisper)
│
└── timeline_conferences.md            # Planning des conférences
```

---

## Conférences couvertes

### Jour 1 — 5 mai 2026

| Conférence | Speaker | Thème |
|---|---|---|
| Can AI Be More Than a Black Box? | Sir Timothy Gowers (Fields 1998) | IA et mathématiques, proof discovery |
| Data Science Is Not AI | Gaël Varoquaux (INRIA / Probabl) | Pensée statistique, calibration, Skore |
| Open Source Community | Bill Ren (Huawei) | Paradigm shift, économie des tokens |
| Fondateur GOSIM | CSDN | AtomCode, XiaoHong, écosystème agent |
| Tile Programming for GPUs | Bryce Adelstein Lelbach (NVIDIA) | CuTile, portabilité GPU |
| Eclipse PanEval | Michael Berns (Eclipse Foundation) | Évaluation IA, AI Act |

### Jour 2 — 6 mai 2026

| Conférence | Speaker | Thème |
|---|---|---|
| Symposium | Niko Matsakis (Amazon) | Rust + agents, skills contextuels |
| From ChatGPT to OpenClaw | Yonghua Lin (BAAI) | Open compute, FlagOS |
| Tabular Foundation Models | Fundamental | TabPFN, données tabulaires |
| LeRobot Humanoïde | Virgile Batto (Hugging Face) | Robot bipède open source |
| SkillFoundry | Charbel Dandjinou (Reflexion Robotics) | Boucle agentique RL robotique |
| Amazing Hand | Jérémy Laville (Pollen/HF) | Main robotique open source |
| Robotics with Zenoh | Julien Enoch (ZettaScale) | Middleware robotique Rust |
| AI Agents Learn Invisible Shortcuts | Quentin Delfosse (Google Intrinsic) | RL symbolique, corrélations spurieuses |

---

## Outils utilisés

- **Transcription** : [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (large-v3, int8),
- **Rédaction** : assistée par IA (nettoyage des transcriptions, structuration du rapport)
- **Vidéo** : filmé au S24 Ultra, 4K 60fps

---

## Licence

Usage personnel et académique. Les photos et vidéos sont la propriété de leurs auteurs respectifs. Les transcriptions sont des retranscriptions personnelles à des fins de notes.
