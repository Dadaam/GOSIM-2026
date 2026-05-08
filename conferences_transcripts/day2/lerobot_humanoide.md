Voici la transcription épurée des bégaiements, des répétitions et des hésitations, tout en conservant le ton naturel et les informations techniques. J’ai gardé les pauses logiques et les tournures de phrase qui donnent du rythme au discours.

---

Here with my old robot, a full metal robot design that I designed during my studies.

My goal in life is to build a robot and to experiment in the real world.

So about the robot: this robot right now is seventy centimeters tall, weighs twelve kilograms, and costs only around two thousand to five hundred euros. It’s built entirely with off-the-shelf parts and 3D printed parts. The aim is to be able to build the robot in a few weeks, not in a few years, even if you don’t have access to heavy machinery or a 3D printer.

The robot is able to squat, to squat slowly or to squat fast. And since last week, it is also able to stand by itself and do a small step to recover from perturbation.

Now that we have seen that the robot seems able to kind of work, we can see why it shouldn’t work. First, it’s a fully 3D printed structure, so it’s kind of flexible. Here it’s the T-zero of the leg with a weight of seven kilos on it, and you can see it’s quite flexible. The actuators are RoboSwan actuators. They are not that strong, and they are good for their price. They are quite cheap, but it’s easy to break them. And also, because it’s plastic, you can see here the robot can break. But as it’s plastic, you can also easily repair it.

In this experiment, both legs broke at the same time. It was kind of bad, but the day after, the robot was fully rebuilt. Quite nice.

That’s also a good thing about this robot: it’s really fast to iterate on it. You need around five days to 3D print everything, every part of the robot. It’s really cheap. The aim is really to break the robot, to experiment with the robot in the real world, to break it, to print it, and to rebuild it until you have something that is good for you.

So the aim is to have a robot that you really want to break, that you want to experiment with.

About this robot: first, it’s fully open source. Everything that I will present from now on will be released or is already released. Every part of the robot is on OpenSCAD and is fully accessible. The aim of this design is to be accessible. I try to have low complexity inside OpenSCAD and also to have some kind of parametric designs to help with the conception.

My work on this robot was not just to build a robot, but also to try to build some optimality inside the design. And we will see just after that I’ve used a co-design approach on the robot.

If you take a closer look, we will be able to see the robot closer after the demo. But there is the hip and no axis on the hip half effect. It’s because it’s been optimized to reduce the torque consumption on the robot. For that, I’ve used not AI control methods, but classical control methods like optimal control to fine-tune the hip axis orientation.

For that, I use OCD to modelize side walking motion like this, to modelize also forward walking motion like this. And with this, you are able to obtain the torque consumption of every actuator inside the robot. And then you can try to minimize the torque consumption of the robot by fine-tuning actuator placement, actuator orientation, leg length, and everything.

That’s why the conception is parametric. It’s because you want to be able to iterate fast between the optimization phase and the real robot process. So yeah, you can simulate and test in a virtual world quite fast. This is a co-design approach, and it will be released also in a few weeks. I promise.

About sim-to-real: when you want to do a real robot, there is a big gap between simulation and reality. In simulation, everything tends to be quite simple. Let’s say you want to make this robot work in simulation. I think with MuJoCo, now in one hour you have something that kind of works in simulation, and in ten hours you should have something like this, which works quite well in simulation. But the sim-to-real gap is really big, especially with plastic parts, with a lot of deformation and with a lot of friction that can occur in the different joints.

So you need to have a good identification method. Instead of doing identification of the physics model of the robot—so trying to find the friction with classical methods, like making the actuator move and look at the response of the actuator to find the friction and everything else, like armature, for example—we do the opposite. We make the robot move in real life, and then we fine-tune the simulator parameters to match reality.

For that, we use a dataset, the robot dataset format, to acquire a lot of data from the real robot. And then we replay this dataset to the simulation and tune the simulation until the simulator matches reality. So we do real-to-sim. It kind of works, as you can see here. It’s the response of the hip Z vector, the first one of the leg here. In simulation, in orange, and the simulation response and the real robot response match quite closely. So we are able to simulate quite well the robot. And this enables better sim-to-real transfer.

Still, it’s not that easy because right now it’s just actuators that are tuned and not the full response of the whole body. So we don’t track flexibility or nonlinearity in the system.

Also, the aim is—so as I said at first—the aim is to break the robot, but not to break it too fast because we still don’t want to repair the robot every day. So there is a lot of safety inside the robot to avoid dangerous behavior. And this has enabled me to do sim-to-real experiments for two months without breaking the robot.

This is one of the first policies that ran on the robot. So the robot seems able to do things, but you see it fall at the end. It’s the same on policy B. It’s not stable. There’s a lot of shaking in the legs. This policy was trained without full identification of the robot, and yeah, it’s kind of bad. And the last policy, the robot falls and stays on the floor. Of course, I did the identification just after. And even after all these experiments, with a lot of shaking, a lot of impact on the robot, it does not break. It has broken only one time, two weeks ago, basically, and it broke both legs at the same time. I don’t know exactly what happened or why it failed.

So now we have this bipedal robot. I did this presentation two weeks ago, and the robot was not able to stand alone. But since last week, it is able to stand alone, and I will show you a video later.

The upper body is still missing. If you go on the GitHub I showed before, there is an upper body model, so with an arm model. Also, the shoulder of the robot here is optimized to reduce the torque consumption of the shoulder over push-up motion and the carrying box motion. Basically, with this actuator and this shoulder configuration, the robot should be able to do a push-up on one hand without hitting any torque limit on the shoulder.

Now, why you should care about this project. Right now, if you want to do humanoid robotics, you can buy kind of expensive robots. The G1 is not that expensive, but still, fifty K is a lot for everyone, I think. And they are hard to repair, so you don’t want to break the robot. You will be really sad when you run experiments.

If you do your own robot, it will be really easy to experiment with it. And that’s why I think Unitree or Boston Dynamics or AGT Robotics are very strong in humanoid robotics because they build their own robots. And so they are able to try dangerous policies on the robot. And if the robot breaks, they don’t care. They can rebuild one in a few hours, basically.

So if we are capable of doing this with LeRobot, then maybe we will be able to match the crazy behavior we’ve seen in the G1 or the Atlas robot, for example.

So basically, what do we need now? We need to build our own robot, for example with LeRobot. We need then break our own robot to know how they behave and to really understand this robot. And we can repeat this a lot of times until we are able to build a good sim-to-real transfer and to obtain a good policy.

Just before, I have this video here of the robot standing and doing some small recovery steps. So this robot, now I’m certain, is able to walk. Still, it’s not great at walking yet, and there is still some improvement needed in the sim-to-real transfer. But yes, this robot seems to be quite good.

Thanks for listening, and again, if you have any questions, feel free.

---

---
### Mon avis

C’est une présentation **ultra-concrète**, et franchement, ça fait du bien de voir un projet qui assume son côté **"low-cost, open-source et cassable"**. Voici ce qui m’a marqué, sans filtre :

**Le truc qui détonne** : LeRobot, c’est un peu le **"Raspberry Pi de la robotique bipède"**. Un robot à 2-5k€, imprimé en 3D, avec des pièces du commerce, et conçu pour **casser, réparer, itérer**. C’est l’antithèse des robots à 50k€ comme le G1 de Unitree ou les monstres de Boston Dynamics. Et c’est exactement ce dont la recherche en robotique a besoin : un **terrain de jeu accessible** pour tester des algorithmes sans avoir peur de tout péter.

L’idée de **real-to-sim** (au lieu du classique sim-to-real) est **maligne à mort**. Au lieu de passer des mois à modéliser la physique du robot pour que la simulation colle à la réalité, ils font l’inverse : ils **font bouger le robot en vrai**, enregistrent les données, et **règlent la simulation pour qu’elle matche la réalité**. C’est pragmatique, et ça évite de se noyer dans des équations de friction ou de déformation des pièces en plastique. Le résultat ? Une simulation qui colle bien à la réalité, et donc un **transfert sim-to-real plus efficace**.

**Les choix techniques qui claquaient** :
- **Optimisation du design via contrôle optimal** : Le fait d’avoir utilisé des méthodes de contrôle classique (pas de l’IA) pour optimiser la position des actionneurs et réduire la consommation de couple, c’est **du solide**. Ça montre qu’ils ne se la jouent pas "deep learning everywhere", mais qu’ils utilisent les bons outils pour le bon problème.
- **Paramétrique et open source** : Tout est sur OpenSCAD, avec des designs paramétriques. Ça veut dire que n’importe qui peut **adapter le robot à ses besoins** (taille, poids, puissance des actionneurs…). Et comme tout est open source, la communauté peut contribuer.
- **Sécurité intégrée** : Le robot est conçu pour **ne pas se détruire trop vite**. Deux mois d’expériences sim-to-real sans casse (sauf une fois où les deux jambes ont lâché en même temps), c’est déjà un bon signe.

**Les limites et questions en suspens** :
- **Les actionneurs RoboSwan** : Ils sont bon marché, mais **"faciles à casser"**. Est-ce que c’est un point bloquant pour des utilisations intensives ? Ou est-ce que la facilité de réparation compense ?
- **Le sim-to-real** : Ils ont réussi à faire matcher la simulation pour les actionneurs, mais **pas encore pour la flexibilité du corps ou les non-linéarités**. C’est un défi connu en robotique : les modèles simplifiés (rigides) ne capturent pas toute la complexité du monde réel.
- **L’upper body** : Il est en design, mais **pas encore intégré**. Un robot bipède sans bras, c’est bien, mais pour des tâches utiles (porter des objets, interagir avec l’environnement), il va falloir attendre.

**Pourquoi c’est important** :
- **Démocratisation** : Si LeRobot tient ses promesses, ça pourrait **ouvrir la robotique bipède à des labos, des makers, ou même des particuliers** qui n’ont pas 50k€ à claquser dans un G1.
- **Recherche accélérée** : Plus il y a de robots en circulation, plus on peut **tester des algorithmes de contrôle, de marche, ou de récupération** rapidement. Et comme le robot est conçu pour casser, les chercheurs peuvent **pousser les limites** sans stress.
- **Alternative aux géants** : Boston Dynamics, Unitree, AGT Robotics… Ces boîtes dominent parce qu’elles **construisent leurs propres robots** et osent les casser. Avec LeRobot, Hugging Face pourrait **donner cette capacité à la communauté open source**.

**Ce qui m’a fait sourire** :
- Le mec qui assume son robot en plastique qui plie sous 7 kg. **"C’est flexible, mais on répare facilement"** → C’est le mindset parfait pour un projet open source.
- La phrase *"The aim is to break the robot"* répétée plusieurs fois. C’est **libérateur** : enfin un projet qui ne traite pas son robot comme un bébé fragile.
- Le fait qu’il ait **cassé les deux jambes en même temps** et réparé en un jour. Preuve que le design est vraiment fait pour ça.

Si tu t’intéresses à la robotique ou à l’IA embarquée, ce projet est **à suivre de près**. Voici pourquoi :
- **Pour tes outils de red-teaming** : Un robot open source et cassable, c’est une **cible idéale** pour tester des attaques physiques (ex. : perturber sa marche avec des inputs malveillants).
- **Pour tes projets LLM** : Imagine un **LLM qui contrôle ce robot** (via des prompts en langage naturel). Ça pourrait être un terrain de jeu pour tester des interfaces homme-robot.
- **Pour l’aspect "low-cost"** : Si tu veux monter un labo de robotique sans te ruiner, LeRobot pourrait être une **bonne base**.

**Ce qui manque** :
- Une **démo en direct** (ou au moins la vidéo promise) pour voir le robot marcher.
- Des **benchmarks** : Combien de temps il tient debout ? Quelle est sa vitesse de marche ? Combien de pas il peut faire avant de tomber ?
- Un **guide pour reproduire le robot** : Est-ce que n’importe qui avec une imprimante 3D peut le construire ? Quelles sont les compétences requises ?

---
En résumé : **Humanoïde, c’est le projet qui pourrait rendre la robotique bipède accessible, itérative et fun**. C’est encore un work-in-progress, mais l’approche est **rafraîchissante** : pas de bling-bling, pas de promesses creuses, juste un robot conçu pour **apprendre en cassant et en réparant**. Si Hugging Face arrive à fédérer une communauté autour, ça pourrait devenir **le standard open source de la robotique légère**.

