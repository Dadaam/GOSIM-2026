I'm Jérémy, and I work for Pollen Robotics, which is now part of HuggingFace. I'll give a short introduction first, and then we'll get into the design choices we made to build this robotic hand.

This project began in early 2025, during a period of organisational change. We made the observation that all high-performance robotic hands were very expensive — they embedded a lot of actuators directly in the hand itself, which is not what we wanted. We wanted something low-cost with expressive and grasping capabilities, with all actuators embedded in the hand so that it could be mounted on any arm. And especially for the Reachy 2 robot, that was the goal.

Based on that observation, we took inspiration from a very impressive hand released by a South Korean lab: the **HILDA hand** *(note: acronym uncertain — possibly "Highly Integrated Linkage-Driven Actuation")*. It's a remarkable hand because it uses a specific linkage mechanism to actuate the fingers — I invite you to look it up, it's impressive. That was about a year ago, and since then many other impressive hands have been released too. But at the time, it was state of the art. The problem with that hand is the cost — it uses linear actuators and custom mechanical parts manufactured with CNC machines, plus custom PCBs. So we decided to keep the same concept but simplify it dramatically.

All the key features we wanted drove almost all of our technical choices. We wanted **low cost** — so we use hobby-grade servo motors inside the hand with fully 3D-printable parts. We wanted it to be able to **grasp** — so all fingers have flexion/extension motion, and there's an opposable thumb to enable pinching and power grasps. We also wanted it to be **expressive** — abduction/adduction motion is very important for that, and we tried to make it look friendly and easily acceptable by people. We also wanted it to be **self-contained** — meaning all actuators are embedded in the hand itself, not in the wrist or forearm. Using under-actuated mechanisms is a good match for that constraint. And finally, we wanted it to be **easy to build** — that's the whole point of open source. If you make something open source, you want it to be buildable by anyone. So we chose tendons combined with a specific mechanical arrangement.

The result: a four-finger hand with eight degrees of freedom. Fully open source. Quite lightweight. And very low cost — you can build it yourself for around **$200**.

*(live demo shown)*

You can see flexion and extension of the fingers, abduction and adduction — which gives it a very natural and friendly feel — and the motion is quite fast. Pretty capable.

---

The design was released on our GitHub repository in July 2025, under the **Apache 2.0 licence**. Everything is available in the repository: mechanical design files, 3D files, bill of materials, assembly instructions, and basic software with demo scripts. There's also an advanced demo with hand-tracking capability. Since the release, we've reached more than **2,000 GitHub stars**. The community is growing fast, and some Chinese companies have already started selling it as kits. I'm not sure how they can price it that low, but there it is.

We also recently released an updated version — more on that shortly.

---

Now let me get into the technical choices. Focus on the finger mechanism. The finger mechanism uses only two phalanges. It's an **under-actuated mechanism**, meaning the two phalanges are linked together — you cannot drive one independently of the other. We use a **parallel mechanism** to drive both flexion/extension and abduction/adduction. When both motors run in the same direction, we get flexion. When they run in opposite directions, we get abduction. We use hobby servo motors with a **four-bar linkage** — a standard mechanical component — and rigid links, because we didn't want to use tendons in the fingers. The finger skeleton is designed as a rigid structure, like bones, but all of it is covered by a soft outer skin, which adds compliance and improves grasp contact.

One challenge in designing the finger was miniaturisation — we wanted to minimise the size to fit everything inside. We wanted the finger to close almost completely: about 90 degrees of flexion for each phalanx segment, and 20 degrees for abduction. Based on that, with the servo motor available, we have roughly half a turn of usable range, which with a 5mm moment arm gives about 10mm of linear displacement. We kept most of that range for flexion/extension and used a smaller portion for abduction — this was the main design challenge.

The hand assembly is straightforward: four vertical fingers arranged in a palm. Three are fixed to the main structural palm part, and the thumb is fixed to a separate wrist structural part. We kept human sizing, and we put the thumb in opposition with the fingers — specifically the index finger — so that a precision pinch is possible. The index finger is placed closest to the thumb for that reason. And all the mechanical parts are covered with a soft outer layer, which is better for grasping and for compliance.

One of the challenges was the number of fingers. Each finger is not very wide, but four of them together in a human-scale palm is too wide. So we decided to include only three fingers plus the thumb — the pinky is missing. We did prototype a pinky, but it didn't make the final cut. Another challenge was placing the thumb in the right position relative to the index finger. We use the abduction/adduction motion of the thumb to bring it directly in front of the index finger when fully abducted, enabling the pinching capability. We can also spread the thumb laterally to offer more expressivity — many gesture patterns become possible.

---

We ran grasping tests, both mounted directly on the **Reachy 2** robot and standalone. The hand can handle all sorts of objects: tiny objects, round objects, spherical objects, triangular ones — though not in every configuration perfectly.

---

Community feedback and the v2 update. As I said, a strong community has grown around this project. People have built it themselves and added features — a desktop stand, swapped in cheaper servo motors with torque control, designed a wrist interface for the **SO-ARM** *(an open source robot arm from the UK)* to use the Amazing Hand on it. More recently, someone built an interface to drive each finger independently more easily.

The hand has been deployed on several robot platforms — the SO-ARM as mentioned, mainly for university or maker projects. One person built a full open source 7-DoF arm from scratch and used an Amazing Hand remix. Some companies have even started putting this hand on commercial robots.

We also noticed some interesting research uses. A university in Belgium added tactile sensors inside the fingertips — a very relevant project because tactile sensing is currently missing from the design. MIT used the hand to test a new **muscle ultrasound interface** — the goal was to control the hand using ultrasound sensing of muscle deformation. And a fun one: a Chinese university built what they call a "thousand-hand robot" — many instances of the Amazing Hand on a single robot platform, to study interaction and communication through hand gestures.

---

We also gathered feedback on the original version. The verdict: truly impressive, easy to build, great for educational use — but there's too much backlash in the fingers for precise and repetitive tasks. And the original hand was **not back-drivable**: you couldn't move the fingers by hand when the power was off. This is mainly due to the worm-gear servo motors used in the original version.

The **enhanced version** addresses this. We changed the motors for better ones that offer **full back-drivability** — you can move the fingers by hand very easily. They also provide more torque and more speed. They're more reliable, with less internal backlash, so they're better for precise tasks. Changing the gearbox design also made it significantly quieter. The price did increase — these motors cost more — but it remains reasonable for a DIY build.

*(video demos shown: speed, back-drivability, long-running endurance tests, abduction motion, and — I tried to make it juggle a small object. That's a video I would not try to replicate live. It doesn't work that reliably.)*

Thank you very much.

---

## Mon avis

C'est la conférence la plus concrète et la plus "maker" du lot — un projet réel, open source, avec une vraie communauté, présenté honnêtement avec ses limitations.

**Ce qui est remarquable :** 200$ pour une main robotique à 8 DOF avec mouvements d'abduction/adduction et flexion/extension, entièrement imprimable en 3D et sous Apache 2.0, c'est un vrai coup. La plupart des mains robotiques académiques coûtent entre 5k et 50k. Le fait que des labos comme MIT l'utilisent pour tester de nouvelles interfaces de contrôle trois mois après la release GitHub, c'est la meilleure validation possible.

**Le choix de l'under-actuation** est la décision de design la plus intelligente. Plutôt que d'essayer de contrôler chaque phalange indépendamment — ce qui explose le nombre d'actionneurs — ils acceptent le couplage mécanique et récupèrent de la place, du poids et du coût. C'est exactement le genre de compromis que les bons ingénieurs roboticiens font : ne pas singer la main humaine, mais trouver ce qui est suffisant pour le use case.

**Le problème du backlash et de la back-drivabilité** qu'il mentionne est central pour la manipulation en contexte IA. Si tu veux apprendre des politiques par imitation ou par RL avec contact physique, tu as besoin que la main soit transparente mécaniquement — qu'elle cède quand elle rencontre une résistance au lieu de pousser en force. La v2 qui adresse ça est donc une vraie amélioration fonctionnelle, pas juste cosmétique.

**Le lien avec Pollen Robotics / HuggingFace** est intéressant stratégiquement. HuggingFace rachète Pollen pour avoir du hardware open source à mettre dans les mains de la communauté ML — exactement comme ils ont démocratisé les modèles avec le Hub. Une main à 200$ intégrable sur Reachy 2 avec une API Python, c'est potentiellement le "Raspberry Pi" de la manipulation robotique.
