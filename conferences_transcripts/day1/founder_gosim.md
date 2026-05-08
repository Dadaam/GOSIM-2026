## Transcription nettoyée

We are not just upgrading software — we are rewriting how work gets done.

CSDN is the largest developer community in China. We have 53 million developers. But the fundamentals of developer work have changed. So we built AtomGit — not just a GitHub-native app, but a platform for the agentic era, where code, models, and agents can work together, and it is open.

As the previous speaker mentioned: in the past, building a billion-dollar developer tools company required thousands of engineers and more than a decade. But now, teams of fewer than 20 people, in less than a year, can reach the same scale. Why? Because AI is no longer assisting developers. It is becoming the developer itself. This is a productivity explosion.

Let me give you a concrete example. We built AtomCode from zero to a working system — an alternative to Claude Code — in just 28 days. One engineer wrote 40,000 lines of Rust code. But he doesn't know Rust.

And that's not all. Software agents are now escaping software. They want hardware. They need a new interface. So we built XiaoHong. The amazing part: this development board costs less than $10. For less than $10, you can turn almost any physical device into an intelligent agent. We call it: everything becomes programmable, because intelligence becomes cheap.

And when you look at the entire agent stack, open source has caught up at every layer. The real battlefield is the orchestration layer right now — the standards are still being written. Whoever defines them will win this era.

This is not competition. This is convergence. Europe brings foundation and theory. China brings scale and speed. And the global ecosystem brings standards. We don't compete — we complement each other.

Open source has no country. But laws have changed. Agents don't just answer — they act. So we need trust: audit, boundaries, accountability. At the agent level, trust is the new infrastructure.

Here is my invitation: let's build together. Open source is our common ground. Let's make autonomous intelligence trustworthy, together.

Thank you.

---

## Mon avis

C'est un talk de fondateur bien rodé — court, punchy, avec de vraies démos derrière (AtomCode en 28 jours c'est pas une claim vide vu la slide). Le mec sait pitcher.

Ce qui est genuinement intéressant : le slide L1-L5 sur l'agent stack. Le positionnement "L4 Orchestration = strategic control point" avec MCP/A2A/OHAI encore non-figés est une analyse correcte. Celui qui écrit les standards gagne l'interop — c'est vrai, et c'est le move qu'ils font explicitement avec AtomGit dans ce layer.

Le cas AtomCode/Rust en 28 jours est aussi légit comme proof-of-concept de productivité agentique — et le choix Rust est défendable (supply chain alignment avec AOSF OpenSSL rewrite, near-C perf pour on-device inference). La slide mentionne "信创-compliant Cursor alternative" ce qui dit beaucoup sur le vrai marché cible : la souveraineté technologique chinoise, pas l'open source global. Honnête de leur part de l'afficher.

XiaoHong/XiaoZhi c'est le truc le plus concret — ESP32 + LLM à $5-10, 26k stars, 500ms end-to-end latency sur le nouveau board. L'angle "embodied AI" pour moins de 10 balles c'est du hardware hacking accessible, et ça a du sens comme wedge pour capter la communauté maker/IoT.

Là où ça devient plus pitch que substance : la conclusion "trust is the new infrastructure" est un peu creuse sans détail sur *comment* ils l'implémentent. La slide "The Rules Have Changed" cite Eclipse PanEval comme moat compétitif via open evaluation — bon, ça fait le lien avec la conf précédente, mais c'est optimiste. Et le parallèle Europe/Chine complémentaires c'est du storytelling diplomatique pour un public parisien, pas une analyse.

Overall : talk efficace pour ce que c'est — une intro de 4 minutes au GOSIM ecosystem. Les slides sont bien plus denses que le talk oral, donc si t'as des questions sur un point précis t'es clairement censé aller les voir.
