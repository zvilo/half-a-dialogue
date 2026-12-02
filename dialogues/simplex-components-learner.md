# Components of the Learner

*The Simplex Model of Learning — Learner*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** In the context of the learning simplex $`(\mathcal{L},\mathcal{U},\mathcal{D})`$, the learner $`\mathcal{L}`$ is the entity that learns. Can you describe $`\mathcal{L}`$?

**Claude:**

In the simplex $`(\mathcal{L},\mathcal{U},\mathcal{D})`$, the learner $`\mathcal{L}`$ is the vertex that holds an internal model and changes it. Here's a description in layers, from the most general to the most specific.

**1. A state that can change.** At minimum, $`\mathcal{L}`$ has an internal state, its current model of some part of the universe, and learning is a change of that state. For a person the state includes beliefs, skills and intuitions; for a machine it is a set of parameters.

**2. Interfaces.** The learner connects to the other two vertices:
- toward $`\mathcal{U}`$, through *sensing and acting*: perception, experiment, manipulation;
- toward $`\mathcal{D}`$, through *reading, listening, speaking and writing*: the channels of language.

**3. Processing capacities.** Memory (short-term and long-term), attention, reasoning, abstraction and the ability to compare predictions with outcomes. These set the speed and limits of learning.

**4. Priors.** No learner starts empty. Humans bring innate structures (for example, perception of objects and number) and everything learned before. Machines bring their architecture and training. Priors make learning possible and also bias it.

**5. A drive.** Something makes the learner engage: curiosity, need, reward, social pressure. For humans this is motivation; for machines, an objective function.

**6. A self-model.** Humans, and to a limited extent some machines, also have a model of themselves as learners: what they know, what they find hard, who they are. This is metacognition, and it guides what they choose to learn.

So $`\mathcal{L}`$ can be described, abstractly, as a system with an internal model $`M`$, channels to $`\mathcal{U}`$ and $`\mathcal{D}`$, an update rule that revises $`M`$, and a drive that determines which updates are pursued. Whether the learner is a child, a scientist or a neural network changes the details, not the structure.

![A left-to-right pipeline: universe, sensors, attention schema and narrative, language, discourse.](fig/simplex-components-learner-p01-1.svg)

*Figure 1. The learner in the book's model has exactly three components: sensing (input from the universe), the narrative produced by the attention schema in an inner language, and the language Π$`_L`$ that translates the narrative for others in the discourse D. Psychology, memory and motivation live inside these components rather than as extra ones.*


## Prompt 2

**Zvi:** I'd like to understand how the psychology of the learner is represented in the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$. Specifically, I am interested in motivation, engagement, and so on.

**Claude:**

In the basic simplex model, psychology isn't a separate vertex or edge; it lives inside $`\mathcal{L}`$, as properties that control *how* the learner moves along the edges. Here's how the main psychological factors can be represented.

**Motivation: the drive.** Motivation determines whether, and how strongly, the learner engages with $`\mathcal{U}`$ and $`\mathcal{D}`$ at all. In a dynamic version of the model, you could think of it as the "speed" of the learning trajectory, or as a force pulling the learner toward certain regions of the simplex. Intrinsic motivation (curiosity, enjoyment) pulls toward the universe and open questions; extrinsic motivation (grades) pulls toward the parts of the discourse that will be tested.

**Engagement: the activity on the edges.** Engagement can be represented as the intensity of interaction along an edge. Passive reading is weak engagement on $`(\mathcal{L},\mathcal{D})`$; arguing, questioning and building is strong engagement. Chi and Wylie's ICAP framework distinguishes passive, active, constructive and interactive engagement, and these could be read as increasing levels of activity on the edges.

**Emotion: a modulator.** Anxiety narrows attention and reduces working memory; curiosity widens it. Emotion acts as a filter on what passes through the learner's interfaces.

**Self-efficacy: an expectation.** The learner's belief about their own ability (Bandura's self-efficacy) shapes which paths they attempt. A student who believes "I'm not a math person" avoids parts of the simplex.

**Attention: a selector.** Attention chooses which signals from $`\mathcal{U}`$ and which parts of $`\mathcal{D}`$ are processed at a given moment.

**Representation in the formal model.** If $`\mathcal{L}`$ has an internal state $`M(t)`$, the psychological factors are parameters $`\theta(t)`$ of the update rule:
```math
M(t+\Delta t)=F\big(M(t),\ \text{input}(t);\ \theta(t)\big),
```
where $`\theta(t)`$ includes motivation, attention and emotional state. Psychology is then a set of control parameters for learning, not part of the content learned. This keeps the basic model simple while making room for psychology when needed.


## Prompt 3

**Zvi:** And so the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$ hides the psychology of the learner inside $`\mathcal{L}`$ but allows us to extend the model if necessary to discuss these issues.

**Claude:**

Yes, that's a good way to put it. The simplex is deliberately coarse: it identifies the three entities and their relations, and treats each vertex as a black box with an interface. Psychology is inside the learner's box.

This is a standard and useful modeling choice, for three reasons:

1. **Separation of concerns.** The model can discuss the structure of learning (what interacts with what) without committing to a particular psychological theory, which might later prove wrong.
2. **Extensibility.** When psychology matters, for example when discussing motivation in learning with an LLM, we can open the box and refine $`\mathcal{L}`$ into components: a motivational subsystem, an attentional subsystem, a self-model and so on. The rest of the model stays unchanged.
3. **Uniformity across learners.** Treating psychology as internal makes it possible to apply the same model to machines, which have analogues (objective functions, attention mechanisms) but not psychology in the human sense.

In mathematical terms, the vertex $`\mathcal{L}`$ is a point in the simplex, but behind that point stands a whole space of learner states. One could formalize this as a "fibre" over each vertex: the simplex is the base, and the internal structure of each entity is the fibre attached to it. Opening the box means looking at the fibre.

There is one caution. Hiding psychology inside $`\mathcal{L}`$ is a choice of abstraction, and abstractions can make us forget what they hide. In a book about learning with LLMs, where motivation and dependence are central issues, it may help to state explicitly, at the point where the model is introduced, that the learner's vertex contains these factors and that later chapters will open it.


## Prompt 4

**Zvi:** What other aspects of learning are hidden in the learner $`\mathcal{L}`$?

**Claude:**

Several other aspects of learning are also inside $`\mathcal{L}`$. Here's a list, grouped by type.

**Cognitive architecture**
- *Working memory:* the small workspace where new information is held and manipulated. Its limits shape how much new material can be absorbed at once.
- *Long-term memory:* stored knowledge, organized in networks of concepts (schemas). Learning is largely the building and restructuring of schemas.
- *Processing speed and attention control.*

**Prior knowledge and misconceptions**
- What the learner already knows determines what they can learn next. Misconceptions are particularly important, because they're stable, coherent and resistant to correction: the belief that heavier objects fall faster, for example.

**Metacognition**
- The learner's ability to monitor their own understanding and regulate their strategies (Flavell's term). Knowing when you don't understand is the starting point for asking good questions.

**Skills and strategies**
- Procedural knowledge (how to integrate by parts, how to debug code), as distinct from declarative knowledge (what an integral is). Also learning strategies: rereading, self-testing, explaining.

**Identity and self-concept**
- How learners see themselves: "I'm good at proofs", "I'm a programmer". This influences motivation and persistence.

**Embodiment**
- The body's role: gesture, handwriting, physical manipulation. Some mathematical understanding seems grounded in bodily experience, such as counting on fingers or spatial reasoning.

**Development and time**
- The learner's stage of development, and the history of their learning trajectory. A learner is not a fixed point but a process.

**Social layer**
- The learner's relationships, roles and communities, the social context in which learning takes place.

**Values and goals**
- What the learner wants from learning and what they consider worth knowing.

Each of these could be "opened" when needed, in the same way as psychology.


## Prompt 5

**Zvi:** I disagree about the Social Layer. Although there is a component in the learner that is related to sociology, in fact, it is an image of how the learner sees itself. The sociological layers belong to the edge $`(\mathcal{L},\mathcal{U})`$.

**Claude:**

That's a good correction, and it sharpens the model. Let me restate it.

**Inside $`\mathcal{L}`$:** the learner's *self-image as a social being*: how I see my role, my identity in a community, my belief about how others see me. Cooley called this the "looking-glass self": we form our self-concept partly by imagining how others perceive us. Mead's distinction between the "I" and the "me" makes a similar point: the "me" is the internalized view of the social other. This internal image is psychological, so it belongs to the learner.

**On the edge $`(\mathcal{L},\mathcal{U})`$:** the actual social structures: other people, institutions, classrooms, families and relationships. These are part of the *universe* the learner lives in and interacts with. The learner meets them through experience, as they meet physical objects, and they shape the learner through that interaction.

This distinction is valuable for several reasons:

1. **It avoids a category error.** A society is not part of a person; a person's model of their society is.
2. **It allows a mismatch.** The learner's self-image can differ from the actual social structure. A student may believe their classmates think they're weak when in fact they don't. That gap is itself an important object of study, and it can only be described if the two things are in different places in the model.
3. **It keeps the edges meaningful.** Social learning (learning from peers, apprenticeship, belonging to a community of practice in Lave and Wenger's sense) becomes a type of interaction along $`(\mathcal{L},\mathcal{U})`$, parallel to learning from physical experiments.

One question this raises: where do the *social aspects of the discourse* live? Language is social, and the discourse is built by communities. I'd suggest that the discourse $`\mathcal{D}`$ contains the shared texts and language, while the communities that produce them are in $`\mathcal{U}`$. The edge $`(\mathcal{U},\mathcal{D})`$ would then include the social processes by which communities create discourse: peer review, teaching traditions and, now, the training of LLMs on human text.

So I'd revise my earlier list: replace "social layer" inside $`\mathcal{L}`$ with "social self-image", and move social structure to the edge $`(\mathcal{L},\mathcal{U})`$, as you suggest.
