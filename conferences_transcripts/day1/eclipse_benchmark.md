Pas de souci, je fais sans l'exemple — si le format ne colle pas, tu me corriges.

---

## Transcription nettoyée

There is a structural gap in trust, which means that independent tests cannot really confirm developers' claims. As capabilities keep scaling at this rate, it's time that evaluation — and everything that can be measured — scales with it as well.

To frame the presentation, I've picked a few numbers. One is that 90% of frontier models come from industry, and these disclose less and less of their methodology every year. Another is roughly 50% accuracy when leading models are asked to simply read an analogue clock — which illustrates how you always have cases where a model underperforms on an unexpected use case. And then there's the level of trust in the US public in their government's ability to regulate AI effectively; you could find similar figures for Germany and elsewhere. Overall, there is a clear gap between capabilities and trust.

So let's talk about the regulatory landscape. I've been close to some of the early drafts of the AI Act and followed how the negotiations and the trilogues unfolded. The General Purpose AI obligations entered into force before August this year, and we now have full enforcement for most larger providers. But we shouldn't see that in isolation — we also have other regulatory events, like the Cyber Resilience Act coming into force next year. It's part of a wider regime that started with GDPR, the Digital Services Act, the Digital Markets Act, and so on. It doesn't stand alone.

So what does the AI Act actually ask of General Purpose AI providers? Technical documentation, model evaluation — which you can think of as an independent, adversarial assessment — safety and cybersecurity, and copyright and provenance. I'm fully aware that a lot of the copyright decisions haven't fully played out in court, but that uncertainty makes it even harder for anyone building models to decide how much they should disclose on the data front.

There is no real framework today that does all three things at once. And I would argue that until we've seen full enforcement action and regulatory fines, it is very hard to predict what will actually unfold based on texts and articles alone. Part of the difficulty is aligning EU rules covering safety and cybersecurity while trying to build something vendor-neutral and community-governed — built by many actors in collaboration, not controlled by a single party.

So let's look at what PanEval proposes and how it can help address these requirements ahead of the AI Act, in terms of transparency and disclosures.

PanEval is built in a scientific, impartial way for AI reliability — an open-source framework to evaluate foundation models across a wide range of dimensions: performance, safety, robustness, and bias. In my previous life as a consultant, where we had responsible reporting kits and trust-in-AI frameworks, I would have said we had all those tools. But they were not connected, not in sync, not part of a holistic framework. The AI Act and other global regulatory regimes changed that, because now you need a consistent, unified approach.

The framework is licensed under CC0, which makes it broadly compatible with enterprise adoption and downstream commercial use. It covers a wide range of modalities — language, multimodal, vision, and speech models. It was designed to have a multiplying effect across capabilities × tasks × metrics, ensuring that all relevant obligations are covered. We are now beginning to map it directly to the AI Act: Article 15, which addresses accuracy, robustness, and cybersecurity, is covered by 42 evaluation tasks across those modalities. Other articles on transparency, systemic risk, and so on are addressed as well.

Looking in more detail at the evaluator types: under Article 15 and beyond, you can use an LLM-as-a-judge approach for cross-model evaluation, you can assess robustness through various benchmarks, and on the cybersecurity side, much is still to be confirmed — especially with the CRA. It is therefore impossible to claim full coverage today. It's more about readiness and what is operationally feasible right now. For safety, it is already possible to use VideoSafetyBench and to run tests against a standard API.

The goal is to provide transparency for General Purpose AI providers: the ability to scrutinise technical documentation, identify gaps, produce reproducible results, and trace provenance and data lineage. On the Article 31 side — which covers downstream providers — we have arena-style model comparisons, open leaderboards, and additional features. The infrastructure for systemic risk assessment is built across five stages: submission via a standard API, task dispatch, evaluation, scoring, and reporting. The report format is currently JSON, but it can be extended to support various structures, covering the full assessment workflow including incident tracking over time.

A few words about the Eclipse Foundation's role and why this project fits our mission. PanEval started as FlagEval — we were in conversation with the creators in early 2025, and earlier this year they decided to contribute the project to the Eclipse Foundation, opening it to the community in Europe and beyond. The idea is mutual learning: the Chinese track can reflect local regulations and play an active role in benchmarking models under them, while Europe can learn from this work and share its own innovations — keeping the tools as aligned as possible and working toward EU-compliant datasets and solutions.

The setup illustrates the value of open collaboration: you rely on many contributors sharing openly and working together to produce a neutral second opinion on benchmarking results. This yields three concrete outcomes: regional de-risking — each side operates under its own governance, so geopolitical disruptions don't halt operations — shared and preserved innovation, and compliance built in by design from day one.

And last but not least: benchmarking trust is a community job. I've been implementing AI solutions in client environments for a very long time, and whether you're talking about trust in an agentic system or simply taking people on a journey they haven't been on before, transparency is where you have to start.

If you're interested in contributing, there are many ways to get involved: proposing benchmarks, contributing datasets or metrics, or joining as a strategic, contributing, or committee member within the Eclipse AI working group currently being formed. You can also suggest evaluation templates and contribute in many other ways. I hope you'll follow the further development of this project — and feel free to grab a coffee with me afterwards.

---

## Mon avis

La conf est honnête et bien positionnée sur un sujet réel — l'absence de framework unifié pour évaluer les GPAI au sens de l'AI Act est un vrai problème, et PanEval essaie de le traiter sérieusement. Le speaker connaît clairement son dossier réglementaire (il maîtrise les trilogues, les articles spécifiques, le CRA, la timeline d'enforcement).

Ce qui m'a le plus intéressé c'est la structure CC0 + la collaboration FlagEval/Eclipse — c'est un move stratégique intelligent pour contourner la fragmentation géopolitique et avoir une couverture réglementaire multi-juridiction d'emblée. Le fait de construire avec des partenaires chinois *avant* que les normes soient figées, plutôt qu'après, c'est non-trivial.

Par contre, la conf souffre de quelques faiblesses :

**Sur le fond** — Les 42 evaluation tasks pour l'Article 15 sont mentionnées comme si c'était suffisant, mais il n'y a aucun contenu sur ce que ces tasks couvrent réellement ni sur leur robustesse face à du goodharding (un modèle qui overfit les benchmarks de compliance sans être réellement safe, c'est le scénario le plus probable). Le speaker l'effleure avec la remarque sur le CRA, mais le problème est bien plus large.

**Sur la forme** — L'intro avec les stats (90% industry, 50% clock accuracy) est un peu décorative, le lien avec PanEval spécifiquement n'est pas très tendu. Et le point sur le copyright est soulevé sans vraiment être résolu — ce n'est pas une critique, mais il aurait gagné à dire explicitement ce que PanEval ne fait *pas* encore.

**Big picture** — C'est clairement une conf de présentation d'un projet early-stage plutôt qu'une présentation de résultats. Pas de chiffres sur des évaluations réelles faites avec PanEval, pas de comparaison avec d'autres frameworks existants (MLCommons, HELM, etc.). Ça reste dans le registre "voilà pourquoi on construit ça" plutôt que "voilà ce qu'on a mesuré".

Pour quelqu'un dans ton domaine, le truc le plus pertinent à suivre c'est probablement l'axe cybersecurity/Article 15 — c'est là où PanEval est encore ouvert et où il y a clairement de la place pour contribuer des benchmarks offensifs sérieux.
