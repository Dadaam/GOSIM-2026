# SkillFoundry for Robots — Reflexion Robotics
*Transcription nettoyée depuis l'audio original (accent non-natif, erreurs ASR corrigées)*

---

Let me set things up — we are trying to make interesting things in embodied AI.

Today I will not share any demo. I want to share with you some interesting findings and some ideas you can reuse if you are building in embodied AI.

---

## What is embodied AI?

Three years ago I was a research engineer, working in AI and computer vision. We were doing a lot of image recognition, and now a lot of vision tasks are happening — these are now called physical AI tasks. You have object detection, tracking, segmentation, event detection, scene analysis — all of that you can classify as physical AI. But when we say embodied AI, it's a little bit different, because the AI needs to be inside a real robot, be aware of its position in the body, and be able to act in the real world.

---

## What has changed in AI for robotics?

So, what changed in AI for robotics, and why is it becoming so interesting right now?

We have **Transformers**, and Transformers are like the genesis of this evolution in AI, because they scale very well. They work with any kind of data, any modality. So we use them for vision, image, language, and many other things.

In 2022, researchers from DeepMind tried to use Transformers for robotic data. So we have **Gato**, and Gato was a Transformer architecture that puts every kind of modality inside this network — and it worked, a little bit. It was a generalist Transformer, not a VLA.

Then we have another model from DeepMind: **PaLM-E**. PaLM-E was not directly a robot control policy — it was a VLA, and they used the VLA for embodied robotic tasks. It was a multimodal model.

And then we have **RT-1** — Robotics Transformer 1. It takes instructions, language instructions, images, projects everything into a latent space, puts everything in the Transformer, and the output is a robot action.

Then came **RT-2**. RT-2 was the first proper VLA — they really fine-tuned an existing VLM, and obtained the first Vision-Language-Action model. This VLA was not open source. A few months later, we got **OpenVLA**. The architecture of OpenVLA was very interesting. But at this step, the output was just one action — and the action was a vector. They quantized the vectors. They took the dimensions of each joint, for example; in LLaMA, they had 256 special tokens, so they used those tokens for the action output.

---

## Diffusion and flow matching

At the same time, Transformers were one interesting thing in generative AI, but we also had **diffusion**. Diffusion was initially used in image generation — you progressively add noise to your image, and then try to remove it. So we also applied it to robotics, giving us architectures like **diffusion policies**: take image, language, and robot proprioception as inputs, and output an **action chunk** that is used to control the robot.

Then we moved from diffusion to **flow matching**, because diffusion was very interesting but required a lot of denoising steps. The idea behind flow matching is: what if we could learn a vector field to transport directly from noise to the action? It worked very well — already used in image generation — and the path from noise to action is much faster. We also applied it in robotics, and it works, even if you don't see it as frequently in the literature.

---

## Modern VLA architectures

Modern VLAs now combine multiple ideas from all of that. For example, in **OpenVLA-OFT**, we have continuous actions, parallel decoding, and use mean squared error instead of cross-entropy — and it worked very well.

You have **π0** (pi-zero) from Physical Intelligence. The architecture is VLA-based, and they also used a tokenization pre-training phase — they pre-trained the model, then added flow matching action head for action sampling.

And you have **GROOT** from NVIDIA. GROOT is a little bit different because it is a VLA plus a diffusion head for the action — with the proprioception fed not as an LLM input, but as an action head input. One interesting difference in GROOT: the proprioception is not in the LLM input, it goes into the action head. And they have interesting multimodal fusion, like adaptive layer normalization.

---

## Skill-level abstraction and hierarchical architectures

After VLA, we also have **skill-level abstraction**. This also started in 2022, with models that were not VLAs themselves but used to select different skills.

Last year, we started working on our own architecture, and we asked: what if it was possible not to use a single end-to-end policy, but instead have a hierarchical architecture — like a general-purpose LLM or frontier model, where you give it tools in the form of skills, and it can select and orchestrate different skills to perform any action?

When we started digging into this idea, we saw that it was not just our idea — it also appears in **Gemini Robotics**. The first version of Gemini Robotics was a VLA, and now they are also building a hierarchical architecture: Gemini as a planner, calling a second model — the VLA — for execution.

---

## Video generation as a backbone

And now, what is very interesting — and it is not just VLA — is models using **video generation as a backbone**. Instead of a VLA (which is a VLM plus an action head), they use a video generation model and add an action head. This works better in some cases because it is faster during training, and because VLMs don't have any implicit understanding of physics, whereas if a video generation model can generate video with consistent physics, we can say the model has some implicit physical understanding. That may be why it works so well.

We have models like **Cosmos Policy** from NVIDIA, which achieves the best score on the **LIBERO** benchmark, I believe.

There is a lot of debate about what backbone to use. For representation learning, you should look into models like **DINO** or similar self-supervised vision models.

If you are interested in this topic, you should dig into **DiT** (Diffusion Transformers) for action generation. This architecture, instead of taking the final latent features from the video generation model to generate the action, uses features extracted at precise timesteps and at fixed layers inside the Transformer — and combines them with noisy action tokens in a second diffusion Transformer to output the action.

This kind of architecture is emerging right now. You also have **GR00T N1** from NVIDIA, which is very impressive — you can check it on YouTube, you will see a lot of demos, because GR00T has incredible generalization capabilities.

---

## Test-time compute and reinforcement learning

We also have **GRPO** (Group Relative Policy Optimization), thanks to DeepSeek, because DeepSeek released GRPO two years ago in their paper and then used it in **DeepSeek-R1**. Now GRPO is used by many frontier labs for test-time scaling — and we also use it in robotics.

We also have process reward models. In test-time scaling, we put agents in a sandbox environment and, since we are doing coding for example, we can use test results as rewards for the agent. So we put a coding agent in a sandbox and it works until it passes — we can use that as a learning signal via reinforcement learning.

We are also using reinforcement learning for memory, because today we need memory in large coding agents or general agents. Memory is actually used around the agents. There is emerging work on learning memory representations using reinforcement learning — so it's very useful.

In robotics, **reinforcement learning is very bad at sample efficiency**, but it is still an interesting way to discover very interesting policies or strategies, because you have a lot of bias in imitation learning. When you do imitation learning with humans, humans will always choose the most simple path, but there are many different paths. So imitation learning introduces a lot of bias into the dataset.

With reinforcement learning, you have your environment, your rewards, your agent, your policy, and you iterate again and again.

---

## High-frequency policies and sim-to-real

Another way to use reinforcement learning in robotics is for **high-frequency policies** — reinforcement learning works very well for locomotion policies.

As mentioned in previous presentations, we use simulation because of the sim-to-real gap. But today we have very powerful methods to close this gap. I think the gap is almost completely closed. Why? Because we use a privileged **teacher-student** architecture. By training the student in simulation with the teacher, we can obtain very strong policies. And with basic **domain randomization**, we can completely close this gap.

This is the architecture and method used in the **GR00T** paper from NVIDIA. They show they can do **one-shot sim-to-real** — you train in simulation and it works directly in reality.

This paper is very interesting — it is the one I like the most. It looks simple because the task is just opening a door. But in this paper they show many interesting things. For instance, they use only vision-to-motor: RGB camera input, motor output — no explicit state estimation. So it is completely in simulation, with massive domain randomization.

But there is a problem with this kind of method: between the teacher and the student, there is what we call a **distribution shift**. To close this distribution shift gap, they use a large GPU cluster — with 64 GPUs for 12 hours, they close this gap.

Here is the key insight — what I call the **Doorman Paradox**: the teacher knows the position of the door, but the student only has its camera. So if the student gets too close to the door, it cannot see the handle. The teacher knows the position, so it wouldn't have this problem. But in reality, this would fail. By using the GPU cluster with massive training, the student learned to step back, find the position of the handle, and open the door.

On the topic of sim-to-real, there is also very interesting work from **Amazon Research** — last year they showed **OmniRetarget**, and OmniRetarget is a sim-to-real method, not one-shot but with very few shots. Few shots because sometimes with a humanoid robot, you don't have the exact physical parameters — the torque of the joint, for example, might be specified as 15 Newton·meters in the spec sheet but not match reality. So you need a few passes between simulation and reality.

But now with domain randomization and compute, we don't fine-tune the robot manually. Instead, we treat reality as just one distribution sample within the distribution the agent already saw in simulation. We randomize friction, gravity, lighting, even motor parameters, and reality becomes just another point that the agent has already seen.

Fast learning can also be combined with generative AI in another way. Two years ago, I was working on **Eureka** in my previous company. What is Eureka? Eureka is a framework where they use **ChatGPT** as a reward engineer. You have your environment, your code, your task description, and at each iteration you give all of that to a coding agent. ChatGPT was very good at proposing interesting reward functions — you iterate many times, propose different rewards, train the model, give it feedback, and iterate. Eureka worked very well, but it was only using scalar feedback from the reward — it was not using vision.

---

## SkillFoundry

Today my coding agents can see the environment. So the question is: what if the coding agent could not only see the feedback of the reward, but also run the training, propose training parameters, monitor the training? My coding agent could be the planner inside the robot. And this is how the idea of **SkillFoundry** was born.

It's not just metric feedback — it's **embodied rollout feedback**. We have the robot point-of-view, we have a third-person view, we have a profile section, and the rollout analysis works like this: I have my computer, my coding agent is coding with me on the project. I say: "OK, now I want to improve my locomotion skill — I want to train a skill I call *go-to-object*. If the robot sees an object and I want it to reach the object, the planner will call that skill and the robot will navigate to the object."

So I want to train this skill. I have the locomotion policy — how can I do that? The idea: the agent will train itself, load the training, monitor the training, iterate and change parameters, like a research engineer. It's like **autonomous skill research for reinforcement learning training**.

Unlike Eureka — which only works on the reward — we can work on the reward, the training setup, and the curriculum. And once the training is finished, we have a policy. The same agent then goes inside your robot and tries the policy. We try the robot, the agent receives feedback from using this policy — the point-of-view feedback. When the agent is trying the policy, we use a standard camera to record a video, so we have a video of the rollout. We have the first-person experience, you have feedback, and all of that is stored in the **skill folder**.

So the same model can write the code, watch the robot, and decide the next iteration. I say: "OK, now I want to take you from simulation to the physical robot. Your mission is to evolve — to train all the skills you need in the real world." So don't just train one skill — I will give you a **memory system**. We build a memory, we run experiments, deploy the policy, listen, and iterate.

So the robot does **autonomous skill research** for evolution. It's evolution because the planner wants to use the skill in reality — run, watch, improve. We give the agent tasks that are not solved yet. I give very complex tasks to the robot, and I say: "Find a way, train the skill, and evolve." And the skill should be **agnostic** to other skills — so if you have a go-to-position skill, we don't want it to be a policy tuned for one specific object. And in some iteration, if I say "open the door," the agent can start training a policy to move to the door, then realize: "No, we don't need this specific policy — we need a general navigation policy."

This is the essence of **SkillFoundry**.

You can see the coding session, the coding agent building a memory across different iterations — experimenting, tuning training parameters, applying curriculum learning, deploying the skill in the robot in simulation. With massive domain randomization, it is possible to then transfer to the real world. Then we deploy the skill — the same coding agent uses that skill for a real experience. You can see a Unitree robot navigating in simulation, trying to accomplish a task, then saying: "I cannot do this yet, I need to change my strategy and train again" — coming back into the coding environment, and again and again.

---

## Eureka vs. SkillFoundry

To summarize the difference:

- **Eureka** optimizes reward functions.
- **SkillFoundry** optimizes robotic skill acquisition.

The planner drives the robot through training policies, the skill learns from the real world, and the loop continues.

---

## Skills library and memory

So you end up with a skills library. Currently, we have a **go-to-position** skill, which is very interesting because it works without any SLAM (Simultaneous Localization and Mapping). In the beginning, we tried to use SLAM and 2D maps — the planner would use 2D maps with waypoints to navigate. But now, using the same method as in the domain randomization paper, the robot can simply see an object and navigate to it, using these learned skills.

And as I said, we have a **working memory** and a **long-term memory** to store all these experiments — a RAG-like system so the agent understands what it has already done and what worked.

The planner needs to be **multimodal** and have access to the robot's visual input. Today you can use **Claude** as a planner, for example — it's very fast, it responds quickly, and it can make interesting decisions. And around the multimodal planner, the skills can be of different types. It's not just reinforcement learning policies — you can have an RL policy, or an inverse kinematics controller, a VLA policy, or even a world model as a skill. I can give a world model as a skill to the planner, and it can say: "OK, before doing this action, I will simulate what will happen first."

---

## The reusable pattern

So here is the pattern you can reuse:

1. The agent reads the code and modifies the training setup.
2. It trains the policy, deploys the skill, executes it, and records a video.
3. While using the skill, it performs dynamic analysis, stores what happened, and tries to iterate.

And the goal: the system should create skills **autonomously**.

---

*Thank you. Any questions?*

---

## Mon avis

Cette présentation est **ambitieuse et bien articulée**, même si le speaker est clairement plus à l'aise avec les concepts qu'avec l'anglais oral. Il y a beaucoup de matière. Voici mon analyse, sans filtre.

**Ce qui est original et fort :**

L'idée centrale de SkillFoundry est une extension naturelle d'Eureka (NVIDIA), mais avec une ambition bien plus large. Eureka utilisait ChatGPT pour générer des fonctions de reward — c'est déjà bien. SkillFoundry propose que le même agent : lance l'entraînement, surveille les logs, déploie la politique dans le robot (en simulation puis en réel), regarde la vidéo du rollout depuis le point de vue du robot et d'une caméra externe, et décide seul de l'itération suivante. C'est un **agentic loop autonome pour l'acquisition de compétences robotiques**, et c'est une direction qui fait sens.

La notion de **Doorman Paradox** — l'étudiant (le modèle visuel) ne peut pas voir ce que le professeur (le modèle privilégié avec accès à l'état complet de la simulation) sait — est une formulation simple et pédagogique d'un problème bien connu du teacher-student en RL (distribution shift entre les observations du teacher et celles du student). Le fait de lui donner un nom propre est un bon move de communication.

**La revue de littérature est solide :**
Le speaker fait un bon tour d'horizon de l'évolution des architectures VLA — de Gato à PaLM-E, RT-1, RT-2, OpenVLA, puis π0, GROOT, et les architectures basées sur la génération vidéo (DiT, Cosmos Policy). C'est bien structuré, et la progression est logique. La mention de GRPO et de son lien avec DeepSeek-R1 pour le test-time scaling est pertinente et assez récente pour être intéressante dans ce contexte.

**Ce qui mérite d'être creusé :**

- **Le "planner multimodal" comme Claude** : utiliser un LLM frontier comme planner est une idée répandue (voir aussi la littérature sur LLM-as-planner, SayCan, etc.), mais les détails d'implémentation sont flous dans la présentation. Comment la boucle est-elle fermée ? Quel est le format exact du feedback envoyé au planner ? Est-ce que le planner lit réellement la vidéo, ou juste des logs textuels ?

- **L'autonomie complète** est encore présentée comme un objectif, pas une réalité complètement opérationnelle. Le speaker montre un Unitree en simulation, pas encore en full autonomy réelle. C'est honnête, mais ça relativise les claims.

- **La scalabilité des skills** : construire une librairie de skills appris par RL avec domain randomization fonctionne bien pour des tâches locomotrices (go-to-position, ouvrir une porte), mais qu'en est-il de la manipulation fine ? Les politiques RL pour la manipulation précise sont encore difficiles à obtenir sans démonstrations humaines.

- **Le lien avec les VLA** : le speaker présente SkillFoundry comme une couche au-dessus, avec le planner qui orchestre. Mais si on a des skills RL + des VLA + des IK controllers + des world models, la question de **l'interface commune** entre ces modules devient critique. Comment le planner "appelle" un skill ? C'est quoi l'API ?

**Ce qui est le plus intéressant pour la suite :**

L'idée d'un agent qui accumule de l'expérience dans une **long-term memory** (type RAG) et qui peut rejouer des expériences passées pour décider de la stratégie suivante est vraiment prometteuse. C'est ce qui distingue SkillFoundry d'un simple pipeline Eureka : la **mémoire épisodique** des rollouts. Si ça marche, c'est une brique importante vers des robots qui progressent de façon continue sans intervention humaine.

**En résumé :** C'est une présentation qui mêle une bonne revue de l'état de l'art et une vision originale — l'agent de code autonome comme research engineer pour l'acquisition de skills robotiques. La réalisation semble encore partielle, mais la direction est cohérente avec les tendances actuelles (agentic AI + robotics). À surveiller, surtout si Reflexion Robotics publie des résultats concrets.
