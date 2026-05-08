

Good morning everyone. It's such a pleasure, and a pressure, to speak after two scientists — especially the mathematician and the physicist. So it's an honour for me to stand here at GOSIM 2026 in the city of Paris. For centuries, Paris has been a place where new ideas about civilisation were first written down — from the *Encyclopédie* to the Declaration of the Rights of Man. Paris has quite a habit of giving humanity new frameworks when the old ones no longer hold.

So my name is Bill Ren, and I serve as Chief Open Source Liaison Officer at Huawei, and I also sit on the board of the CNCF and the OpenWallet Foundation. By day I'm not representing any one company — I'm here to talk as an open source builder to a room full of open source builders. The talk is called "Lights-Out Community: Reflections on the Open Source Paradigm Shift in the AI Era."

So let me start with a question I keep asking myself, and asking fellow engineers: what are we actually living through? There's a comfortable answer, and there's the true answer. The comfortable answer is on the left side of the slide: it's just another tooling upgrade. We went from the editor to the IDE to AI — code is being written just faster. But the roads, the cargo, the drivers, the city — productivity goes up, division of labour stays the same, organisational structure stays the same. It's just a faster horse.

But the true answer is on the right: it's the same people, but the substrate of work has fundamentally changed. Collaboration has become AI orchestration, and the rhythm of PR handoffs and standups is being replaced by asynchronous agent boundaries. Tasks are returned not by a colleague after a night's sleep but by an agent at the boundary of a run. And the assumptions we built our companies on are quietly being overturned. So please remember this sentence, because the rest of the talk flows from it: we are not experiencing an upgrade era. We are entering a new world.

I want to be positive for a moment, because the argument I just made isn't just mine — it's becoming a kind of consensus in our field. And it has been expressed most clearly by Andrej Karpathy, co-founder of OpenAI, in a recent talk and essay that I think everyone in this room should watch. Let me give you a brief introduction to his framing. He describes the history of software in three phases. Software 1.0: explicit code, written by humans. Software 2.0: neural networks that learn from data — the software is weights. And Software 3.0, which is the era we've just arrived in: the LLM is the interpreter, the context window becomes memory, and the prompt becomes the new programming language.

This means new building blocks. Karpathy also gave a concrete example: building a small app for menu generation. The application takes a photo of a menu and returns an enriched structured version of that menu. The traditional stack required OCR, a database, rendering, and dedicated development time. He then tried it again with a multimodal model — photo in, structured menu out — and a handful of lines was all it took. The entire menu generation stack was made redundant. The whole stack inverted. A second example is similar: a shell script versus a Markdown document describing intent.

And this leads to what some call *jagged intelligence* — a model that can reason across a 100,000-line codebase but then confidently suggests "walk 50 metres towards your car." It's a direct consequence of the way labs produce training. Compute, capability, and economic value are rapidly evolving. Wherever the frontier models are superhuman, they are superhuman. Where they are not, they can be strikingly below average. So you can think through a problem with an AI, but you cannot outsource to it knowing what is worth pursuing. The last-mile judgment, the taste — that stays with you. And that's precisely why we are entering this new era.

So if we are entering this new era, I want to walk through four dimensions of how it is taking shape.

**The first dimension is leadership.** For 30 years, software was built with humans in the loop. Humans drew every step. AI, when it existed, was a tool you picked up and put down. That was the past. Today, we are giving agents a seat in the loop. Just last month, Claude scored 80.8% on the SWE-bench software engineering benchmark — with a single line of natural language input. AI is no longer next to the workflow. It is inside the workflow, lightly supervised. But most organisations are not ready for human oversight at this scale. The MCP protocol is becoming like USB-C for AI agents — being adopted at impressive scale. When that happens, humans don't supervise each individual node. Humans are pushed up to a higher abstraction layer. This shift is from commanding humans through a process to orchestrating agents through intent. If your job today is to direct humans through a workflow, your job tomorrow is to orchestrate agents through stated intent. That is not a tooling change — that is a leadership change.

**The second dimension is process as ground truth.** In the carbon-era organisation, work was narrated. We had reports, standard meetings, status updates. Outcomes were sometimes visible, but processes were legible to humans in a particular way. Accountability depended on memory and explanation. Heroic work depended on trust. In the agentic era we are entering, every decision becomes a data point. Every decision log captures intent, reasoning, constraints, and outcome — and is machine-readable. The git commit is no longer just a code commit. It is a status report, a handoff record, an audit trail. And this is not just a technical detail — it is a precondition for accountability at scale. If you cannot read the process, you cannot assign accountability across parallel agent workflows. You have no way to know what happened and why. The second shift is: process as ground truth. No narrative — the machine sees what you actually did.

**The third dimension** is one that gets debated mostly in boardrooms, and I want to be precise about it. In traditional software — Microsoft, JetBrains — you needed hundreds of engineers to build a great IDE. Two thousand engineers was normal. Valuations reached into the trillions. Then came the AI IDE generation — tens of billions in valuation. Then came the agent-native generation. Look at NVIDIA: it crossed five trillion dollars in market cap. That is not just a stock market story. That is a story about the computing substrate of human networks being rewritten. Headcount is no longer the unit of capability. The amount of compute one person can leverage — through agents, through models, through parallel workflows — that is what defines their output. A small team with large compute can now build what used to require ten thousand engineers. So when you staff your next organisation, don't ask: how many engineers do I need? Ask: how much compute can each of my engineers access?

**The fourth dimension is where the title of this talk comes from.** In manufacturing, when a factory becomes so automated that it can operate with the lights off — no human operators on the floor — we call it a dark factory, or a lights-out factory. The lights stay off. The robots keep working 24/7. Zero staff. Always running. Something similar is now happening to our open source community, faster than most of us realise. Look at the last two months — the most intensive in the past two years for open source AI. DeepSeek, Qwen 3.0, Gemma, Gemma 501 — four foundation models iterated in a single month. The release cadence has gone from months to days, approaching daily. These projects look very different from the ones we're used to. They are micro-organisations: a few humans plus many agents. The agents are real co-workers. They are decentralised — no project manager, only intent and ownership. Projects don't grow for months anymore. And the software they produce is increasingly disposable: personalised instances, generated, used once, regenerated tomorrow.

So here is a deep shift I want to pause on: source code is changing. For 30 years, source code was written for humans to read, to review, to understand. Now source code is increasingly written for models — passed as context, generated by agents. That is a lights-out community. Open source isn't going away — so let us use this room wisely.

---

**ACT III — The Economic Foundation**

Now let's move to the economic substrate of this paradigm shift. Let me show this in three steps — what I call the **Payment Granularity Revolution: the 100× Law**. Each 10× finer minimum ticket unlocks roughly a 100× bigger market. A 70-year quiet revolution.

**1958 — Credit Card Era.** Diners Club, Visa — the first plastic ledger. Minimum ticket: $3. Market reached: million-scale. High-credit consumers only. The old paradigm: whole-ticket trades equal whole-ticket gates. Large-ticket buy, large-ticket loan, large-ticket subscription. Only the wealthy and large enterprises participate. Every fold of granularity locks out the next billion.

**1999 — Internet Payment.** PayPal, Alipay, WeChat Pay — cash-to-screen, globally. Minimum ticket: $0.03 — 100× finer. Market reached: trillion-scale. Everyone, daily, cross-border. The core law in action: finer granularity collapses the gates. Split to dollars, cents, micro-cents. Everyone, small businesses, AI and machines all participate. Each 100× finer minimum ticket unlocks a 100× larger market.

**2025 — Token / X402.** Microcounting for AI — API, M2M, per-call. Minimum ticket: $0.00002 — 5×10⁴ finer, per-call. Market reached: Trillion+ Agentic market. AI, machines, always-on, global. And every revolution seeds a new infrastructure layer: credit card → consumer finance; Alipay/WeChat/PayPal → mobile commerce and petty-cash finance; X402/Token → AI economy, on-chain micro-services, M2M trade. 2025 and beyond: agentic rails.

*"Each 10× finer ticket → 100× wider world."*

Now on top of this payment layer, look at what's happening on the demand side. The typical user used to pay $15 a month for broadband. In the streaming era: $3 to $5 a month for Netflix or Spotify. Today, a single AI coding plan on a top platform is around $150 a month. I want to repeat that, because it is one of the most striking facts in our industry right now: coding plans on top platforms cost more than students spend on food in some cases. Students skip meals to keep their plan alive. PhD candidates treat AI access as essential research infrastructure. AI assistance is becoming the new generational essential means of production.

What is actually changing is the definition of software consumption. For decades, you bought software for the right to *use* it. Now you also buy the right to *intelligence* — a new layer on top of the stack, not a replacement for the layers below, but a genuinely new tier.

On the right side of the slide, note the Jevons Paradox. William Stanley Jevons observed this in the 1860s: he realised the steam engine had become 100× more efficient, yet coal consumption grew enormously over the following century — because efficiency made it cheap and usable for everyone, exploding total demand. Tokens follow the same logic. As inference becomes cheaper, usage will grow faster than the price falls.

Now I want to say something about tokens specifically, because there is some confusion. A token is not a currency. It is a unit of measurement — a new unit for intelligence. Think of it the way the kilowatt-hour worked in the 1880s. The kilowatt-hour was not a currency — it was the unit that made the electricity industry possible, metering energy in a way that made it tradeable and investable. Tokens are doing the same job for intelligence.

---

**ACT IV — New Infrastructure**

So imagine the agentic era fully arrived. If tokens are the new unit of measurement, what is the new operating system? What is the Android or the Unix of the agentic era? I want to suggest the answer is yet to be built — but the shape is becoming clearer.

Three challenges: **Tech** — deterministic scheduling and security. **Governance** — transparent and accountable. **Inclusive** — multi-polar and GDPR-compliant. No single country and no single company should control the agentic substrate. It has to be globally governed.

The architecture has three layers. At the top, **Apps / Northbound**: IDE Agents, DevOps Agents, Research Agents, Domain Agents. In the middle, the **Agent Orchestration Core**: a Planner for intent-to-DAG decomposition; a Scheduler for parallel dispatch and DAG runtime; Memory supporting working memory, vector stores, and knowledge graph stores; a Reflector for self-evaluation and loop control; a Policy engine for auth, audit, and safety guarding; and a Tool Router covering MCP, functions, and skills. At the bottom, **Distributed Runtime / Southbound**: Sandbox, Container, GPU/NPU, Storage/Net, Edge/Cloud.

Vision in one line: *technically advanced, transparently governed, all-inclusive.*

---

**ACT VI — Huawei Practice**

Let me show concretely what Huawei is doing across this full stack — bottom-up, four layers, end to end.

**L1 — Heterogeneous Compute**: the Ascend/GPU/CPU substrate, unified under the CANN runtime, with NPU, GPU, CPU, and fabric interconnect.

**L2 — Operating Systems**: openEuler for server and cluster environments, openHarmony for edge and device, with a unified scheduler and container/VM layer. The interface contract between L1 and L2 is a POSIX-compatible driver ABI.

**L3 — AI Frameworks and Toolchain**: MindSpore as the training framework, MindX for agent inference, Data/Eval tooling, and a Compiler/IR layer. The interface between L2 and L3 is a standard ABI with an open IR.

**L4 — Self-Evolving AgentOS and Foundation Models**: this is where openJiuwen and openPangu live, with Skill Library, Tool/MCP integration, and Memory/State management. The inter-layer protocol here is A2A, MCP, and an open tool protocol.

Cross-cutting across all four layers: open governance, open licensing under Apache and MulanPSL, SDO standards participation, security audit, community through openAtom, and CI/reproducibility guarantees.

*"Bottom-up, four layers, end to end."*

---

**openJiuwen — A Self-Evolving AgentOS**

Let me go deeper on openJiuwen. The design philosophy has three principles: **Skill as Library** — reusable and composable; **Agent as Service** — callable and stateful; **CLI as POSIX** — unified and scriptable.

The architecture has three layers. At the system service level — L1 — system-level isolation for security, a resource sandbox, and OS-grade scheduling. At the distributed runtime level — L2 — Enterprise ACID for consistency, Elastic Multi-Tenancy for scale, and Distributed State management. At the agent framework level — L3 — a Container Harness, a Runtime Engine, and the self-evolving Jiuwen Shell at the core.

Three production deployments. First, **Huawei Cloud OfficeClaw**: an enterprise agent expert team for knowledge worker augmentation at cloud scale. Second, **PSBC-Claw** with the Postal Savings Bank of China: a financial-grade multi-agent workflow — auditable, regulated, production-grade. Third, **USTC Qianshou**: China's first wet-dry closed-loop research agent — an autonomous lab co-pilot for scientific experimentation.

On benchmarks: openJiuwen is ranked **#1 globally** on GAIA General Agent, and **#1 globally** on BrowseComp-Plus Deep Research.

*"An AgentOS designed for the parallel era."*

---

**Triple Open-Innovation Loop**

The last slide I want to share is what we call the Triple Open-Innovation Loop — chip, model, and hosting platform co-evolving in three coupled cycles.

The three nodes are: **Huawei Ascend 950** — domestic NPU substrate, heterogeneous compute optimised for the token era; **DeepSeek-V4** — SOTA open-source reasoning, co-tuned with the Ascend stack, achieving roughly 1/100th the token cost of comparable models; and **AtomGit** — model weights, code, and benchmarks hosted on a domestic-built, openly governed platform.

The three loops: Loop 1, **Chip ↔ Model** — the Ascend 950 ISA was co-designed with DeepSeek-V4's quantisation graph; each release tightens the other. Loop 2, **Model ↔ Platform** — weights, configs, and benchmarks are hosted on AtomGit with signed checkpoints, public-by-default. Loop 3, **Platform ↔ Chip** — AtomGit CI/CD runs on Ascend clusters; model evaluation results feed back directly into chip silicon revisions.

*"One open chip, one open model, one open platform — three flywheels, one loop."*

---

**Final remarks**

Yesterday's best management process minimised error. Today's best process must shorten the feedback loop. That is where carbon-era tools and silicon-era approaches diverge. Headcount is no longer the unit of capability — compute leverage is. The question to ask your next organisation is not how many engineers you need, but how much compute each of your engineers can access and orchestrate.

Thank you.

---

Mon avis sur la conférence

C'est une conférence hybride — mi-manifeste, mi-analyse de marché — qui souffre un peu de vouloir tout couvrir en peu de temps, mais qui contient plusieurs angles réellement intéressants.

Ce qui est solide : le cadre en quatre dimensions (leadership, process, économie, "lights-out") est bien construit et chaque dimension amène quelque chose de concret. La partie sur l'évolution des paiements — Diners Club → PayPal → X402 — est la section la plus originale de toute la conférence. Réencadrer les micropaiements machine-to-machine comme la troisième étape d'un cycle de 70 ans, c'est une grille d'analyse propre et mémorable. Le parallèle avec les usines "lights-out" pour décrire la communauté open source est bien trouvé aussi — c'est un angle que les gens du mouvement open source ne formulent pas souvent en ces termes.
La référence à Karpathy (Software 1.0 / 2.0 / 3.0) est devenue un passage quasi-obligatoire dans ce type de conférence. Il la cite honnêtement plutôt que de la réattribuer, ce qui est correct, mais ça donne une impression de "slides vus ailleurs" sur cette partie.

Ce qui manque de rigueur : les valuations citées (Cursor, Windsurf, etc.) sont jetées très vite sans source ni date précise, ce qui affaiblit l'argument économique qui est pourtant central. Et la dernière partie sur le management organisationnel arrive trop vite — c'est un sujet qui mériterait une conférence à part entière.
Pour toi : deux choses pertinentes directement. L'argument sur le token comme unité de mesure (plutôt que devise) rejoint la question de comment quantifier le coût d'une attaque adversariale — tu pourrais penser à un red-team budget en tokens. Et la question "what is the Android/Unix of the agentic era?" est exactement la question que les gens qui travaillent sur les standards de sécurité des agents (MCP, etc.) devraient être en train de poser — et c'est une surface d'attaque encore très peu étudiée.
