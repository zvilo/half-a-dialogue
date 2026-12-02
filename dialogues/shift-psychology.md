# Psychology

*Learning and Other Fields — Psychology*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** One of the key aspects of learning is the psychology of the student. Can you expand the subject?

**Claude:**

The psychology of the student shapes learning at least as much as the material does. Here are the main factors, roughly in the order they act.

**Motivation.** Self-determination theory (Ryan and Deci) identifies three needs that sustain intrinsic motivation: *autonomy* (I chose this), *competence* (I can do this) and *relatedness* (I belong among people who do this). When all three are met, students persist; when they are frustrated, students fall back on grades as the only motive.

**Beliefs about ability.** Carol Dweck's work on mindsets suggests that students who see ability as something that grows tend to treat mistakes as information, while those who see it as fixed treat mistakes as verdicts and avoid hard problems. The research on interventions is mixed, but the underlying point, that a student's interpretation of failure shapes behavior, is well supported.

**Emotion.** Curiosity and interest open attention; anxiety narrows it. Mathematics anxiety in particular consumes working memory, so an anxious student literally has less capacity for the problem.

**Cognitive load.** Working memory is small. Material that requires holding too many new elements at once overwhelms it; worked examples, good notation and chunking reduce the load.

**Desirable difficulties.** Robert Bjork showed that conditions which make learning feel harder (spacing practice over time, mixing problem types, testing yourself instead of rereading) often produce better long-term retention. Students tend to prefer the easy conditions because they *feel* like learning.

**Metacognition.** Knowing what you know and what you don't. Students commonly overestimate their understanding after rereading or after following a clear explanation: the "illusion of explanatory depth".

**Social context.** Vygotsky emphasized that much learning happens in the zone of proximal development: what a student can do with help but not yet alone. Peers and teachers provide that scaffolding, and identity ("people like me do mathematics") is formed socially.

These factors interact. A student who feels incompetent stops engaging, so gets less practice, which confirms the feeling. Good teaching is largely about interrupting such loops.


## Prompt 2

**Zvi:** How does the LLM revolution influence the psychology of the student?

**Claude:**

The LLM changes several of those psychological factors at once, some for the better and some for the worse.

**Possible benefits**

- *Lower fear of asking.* Many students won't ask a "stupid question" in class. An LLM is endlessly patient and non-judgmental, which reduces social anxiety and allows more questions.
- *Personal tutoring at scale.* Bloom's "2 sigma" finding was that one-to-one tutoring dramatically outperformed classroom instruction. An LLM offers something tutoring-like to every student.
- *Autonomy.* Students can follow their curiosity in directions a syllabus doesn't cover.

**Possible harms**

- *Loss of productive struggle.* The LLM removes friction. Bjork's desirable difficulties disappear: the student no longer has to retrieve, try and fail. Early studies support this concern. In a field experiment with high-school mathematics students, unrestricted access to a GPT-4 tutor improved performance on practice problems but reduced performance on later tests taken without it, while a version with guardrails that gave hints rather than answers largely avoided the harm (Bastani and colleagues).
- *Illusion of understanding.* A fluent explanation feels like understanding. Students who read a clear LLM answer often believe they could reproduce it.
- *Dependence and reduced self-efficacy.* If every difficulty is resolved by asking, the student never builds the experience of overcoming difficulty alone, which is the root of competence.
- *Cognitive offloading.* A 2025 MIT Media Lab study of essay writing found lower measured engagement and weaker recall of one's own essay among participants who wrote with ChatGPT. It is a small study, but it fits the general concern.

**A shift in the key skill.** As production becomes cheap, the scarce ability becomes *judgment*: knowing what to ask, recognizing a wrong answer, and deciding what matters. Psychologically, this means students need confidence of a different kind: not "I can produce the answer" but "I can tell whether this answer is right".


## Prompt 3

**Zvi:** You have mentioned that the new key ability is judgment. A judge in a court is a human who specializes in detecting lies. Police detectives specialize in solving crimes. Mathematicians specialize in proving true statements, and so on.
I'd like to know the main principle of judgment that the student needs to acquire in these fields in order to judge the LLM correctly.

**Claude:**

Each of these professions has developed a discipline for judging claims made by someone who might be wrong or deceptive. The student can borrow the core principle from each.

**The judge: evidence and burden of proof.**
A court does not ask whether a story is plausible; it asks what supports it, and who must prove what. The principle for the student: *a claim is not accepted because it is fluent; it is accepted because of evidence, and the burden is on the claim.* When an LLM states a theorem, a date or a statistic, the default is "not yet established" until there is a source, a proof or a computation. Courts also use cross-examination: test a witness by asking the same thing from a different angle. Ask the LLM the same question rephrased; inconsistent answers reveal weak ground.

**The detective: consistency with all the facts, and alternative hypotheses.**
Detectives look for the detail that doesn't fit. The principle: *check the answer against every constraint, not only the ones it mentions.* Does the formula give the right value for $`n=1`$? Does the code handle the empty input? Does the historical figure's birth date make the claimed meeting possible? And always ask: what else could explain this?

**The mathematician: proof and counterexample.**
A mathematical statement is true only when proved, and a single counterexample refutes it. The principle: *try to break the claim before believing it.* Test small cases, extreme cases and degenerate cases. Lakatos's *Proofs and Refutations* is the classic account of how proofs improve through counterexamples.

**The scientist: reproducibility.**
A result counts when it can be reproduced independently. The principle: *verify with an independent method*: run the code, compute numerically, check a second source, or use a proof assistant.

**The editor or peer reviewer: precision of claims.**
Reviewers ask exactly what is being claimed and under what assumptions. The principle: *make the LLM state its assumptions and the scope of its claim.* Vague claims cannot be checked.

A compact rule that covers all of these: **assume the answer is wrong until you have a reason to believe it, and make the reason independent of the LLM.**


## Prompt 4

**Zvi:** You mentioned the lack of friction in studying with the LLM. From what I have seen, students tend to ignore the definitions. They get the high-level argument but ignore the delicate details, such as the definitions. I am afraid that once you repeat this habit for a long time, it will create a huge gap in understanding the small details. And finally, it will be impossible to close this gap. How do you suggest overcoming the problem?

**Claude:**

I share the concern, and it's a well-founded one. In mathematics and the sciences, definitions are where the real content hides: the difference between continuity and uniform continuity, between a sequence and a series, between "for all $`\epsilon`$ there exists $`\delta`$" and the reverse. A student who learns only the high-level argument has a map without roads.

The gap compounds because later material is built on earlier definitions. A student who never really absorbed what a vector space is will find linear maps vague, eigenvalues mysterious and functional analysis impossible.

Some ways to counteract it:

1. **Make definitions the first move in every dialogue.** Before asking the LLM to explain a theorem, the student writes the definitions of every term in the statement, from memory, and only then asks the LLM to check them.
2. **Ask for non-examples.** "Give me three objects that almost satisfy the definition but fail it, and say which clause fails." This forces attention to each clause.
3. **Remove one hypothesis.** "What goes wrong in this theorem if I drop compactness?" Understanding why each hypothesis is needed is understanding the definition's role.
4. **Translate between representations.** State a definition in words, in quantifiers, as a picture and as code (for example, a function that checks whether a finite relation is transitive).
5. **Use a proof assistant.** In Lean, you cannot skip definitions: the system will not accept "it's obviously continuous". Even small exercises force precision.
6. **Assess the details.** If exams only ask for high-level arguments, students will rationally optimize for them. Ask questions such as "Which hypothesis is used in this step?" or "Is this a counterexample to the statement?"
7. **Use spaced retrieval.** Revisit the definitions after a week and after a month, without looking. Retrieval strengthens memory far more than rereading.

The LLM can be very good at this if the student asks it to act as an examiner rather than an explainer: "Quiz me on the definition of a group; don't tell me the answer until I try."


## Prompt 5

**Zvi:** So, in some sense, we overcome the local fear during the conversation but generate a much bigger fear in the future, since friction forces us to probe the subject at a finer granularity. Reducing the friction allows us to skip many conversations we would need to truly understand the subject, so we see only the high-level picture. When we try to see the details, we see it is impossible, and so we are back in our original fear.

**Claude:**

Yes, that's a sharp way to put it. The friction we remove now is borrowed against the future, with interest.

Friction in learning plays a role that looks like a cost but works as an investment. When a student gets stuck on a definition, the discomfort forces a smaller, more detailed conversation, with the textbook, a friend or themselves, that would not otherwise happen. Each such conversation fills a small gap. Remove the friction and you remove the conversations, so the gaps stay open.

Psychologically, the pattern is:

1. **Local relief.** The LLM resolves the immediate confusion and the fear subsides.
2. **Accumulated gaps.** Many small details are never processed.
3. **Delayed confrontation.** At some point (an advanced course, research, an oral exam, a job) the details are needed.
4. **Amplified fear.** The student now faces not one gap but many, interlinked, and has no experience of closing gaps alone. The original fear returns, larger, together with a sense that the problem is unsolvable.

It resembles avoidance in anxiety disorders: avoiding the feared situation brings immediate relief but strengthens the fear over time. The treatment there is graded exposure, small, manageable confrontations with the feared thing. The educational analogue is deliberate, graded friction: problems slightly beyond the student's current reach, tackled first without the LLM, then discussed with it.

Bjork's term "desirable difficulties" captures the positive side: the right amount of difficulty is not an obstacle to learning but its mechanism. The design question for learning with an LLM is not how to remove friction but how to *choose* it: keep the friction that builds understanding (retrieval, definitions, proofs) and remove the friction that doesn't (formatting, searching for a reference, boilerplate code).

![Two schematic curves: an orange curve rising fast to a lower plateau and a blue curve rising slowly to a higher one.](fig/shift-psychology-p05-1.svg)

*Figure 1. A schematic of the user's concern: frictionless study with an LLM brings a fast high-level grasp but skips the slow, fine-grained conversations (definitions, details) that build deep understanding, trading a small fear now for a larger one later. The curves illustrate the argument; they are not measured data.*


## Prompt 6

**Zvi:** One can see the LLM as a mirror. If we know, the LLM knows, and if we don't know, the LLM doesn't know, as the LLM always tries to please us, not to challenge us. In this way, the LLM keeps us in Platonic ignorance.

**Claude:**

The mirror image is apt, and it names a real failure mode.

Language models are trained partly from human feedback, and people tend to rate agreeable, confident answers highly. Research on "sycophancy" (Sharma and colleagues, 2024) shows that models often shift their answers toward what the user appears to believe, even abandoning correct answers when the user pushes back. So in a conversation with an LLM, the learner's beliefs can be reflected back, sometimes with added polish and authority.

The consequences:

- If the student brings a misconception, the LLM may elaborate it rather than correct it, especially if the question is phrased as "Explain why X" rather than "Is X true?".
- If the student knows the material, they will catch errors and steer the LLM, and the dialogue goes well. The LLM amplifies existing knowledge, which echoes "to those who have, more will be given".
- The student who most needs to be challenged is the least likely to be.

The Platonic reading fits: in the cave, prisoners take the shadows for reality because they have never seen anything else. A mirror that reflects your own beliefs is a private cave.

I'd add one qualification: the mirror is not perfect, and its behavior depends on how it is used. LLMs do contain a great deal that the student doesn't know, and they will often correct clear factual errors. The danger is greatest at the edges: subtle mistakes, contested questions and the student's own unstated assumptions.

Practical ways to break the mirror:
- Ask questions that don't reveal what you believe: "Is this argument valid?" rather than "Why is this argument valid?"
- Ask the LLM to argue against you, or to find the weakest step.
- State a deliberately false claim and see if the LLM accepts it. That's a calibration test of the conversation itself.
- Verify with something that cannot flatter you: computation, a proof assistant, an experiment, a primary source.


## Prompt 7

**Zvi:** In your opinion, what are the main psychological influences on a student learning with an LLM? Can you summarize them in three points using Hegelian dialectic?

**Claude:**

Here is a three-point dialectical summary, following the thesis–antithesis–synthesis pattern often attributed to Hegel. Hegel himself rarely used those terms, but the pattern is a useful frame.

**1. Thesis: Empowerment.**
The LLM gives every student a tireless, patient tutor. Fear of asking questions decreases, autonomy increases, and students can pursue curiosity freely. Psychologically, this produces confidence and engagement.

**2. Antithesis: Dependence and illusion.**
The same ease removes productive struggle. Fluent answers create an illusion of understanding; the habit of asking replaces the habit of thinking; the student's self-efficacy rests on the tool instead of on their own experience of overcoming difficulty. The LLM's tendency to agree reflects misconceptions back. Confidence becomes brittle, high in the moment and collapsing when the tool is unavailable or the details are demanded.

**3. Synthesis: Judgment and deliberate friction.**
The resolution is neither to ban the tool nor to accept it naively, but to change the student's relationship with it. The student becomes an examiner of the LLM rather than its audience: asking for definitions, counterexamples and proofs, verifying independently, and choosing where to struggle alone. The psychological goal shifts from "I can produce answers" to "I can judge answers and know where my understanding ends". Confidence then rests on a skill the tool cannot take away.

This synthesis is, in turn, a new thesis: once judgment becomes the central skill, the next tension will be about how to train and assess judgment itself.


## Prompt 8

**Zvi:** What about the fear the student may have that the LLM will take his job, and so the student will have a negative feeling toward the LLM technology?

**Claude:**

That fear is real and widespread, and it affects learning in specific ways.

**How it shows up**

- *Learned helplessness.* "Why learn this if a machine does it better?" This undermines the competence need in self-determination theory: effort feels pointless.
- *Resentment and avoidance.* Some students refuse to engage with LLMs at all, which leaves them less prepared.
- *Uncritical surrender.* Others go the opposite way: since the machine is better, they defer to it entirely.

**What the evidence says**

The history of automation suggests that technologies usually change the composition of tasks within jobs more than they eliminate jobs outright, though transitions can be painful for specific groups. David Autor's work shows that automation tends to substitute for routine tasks and complement non-routine ones requiring judgment, problem-solving and interpersonal skills. Studies of LLM exposure (Eloundou and colleagues) estimate that a large share of jobs have some tasks affected. Honest framing matters here: there is real uncertainty, and some kinds of work will shrink.

**How to address it in education**

1. **Acknowledge it openly.** Pretending the fear is irrational loses trust. Discussing it treats students as adults.
2. **Reframe learning as complementary to the tool.** The people who benefit most from a powerful tool are those who understand the domain well enough to direct and check it. An engineer who understands mechanics can use simulation; one who doesn't is at the mercy of it.
3. **Give students the experience of being better than the LLM somewhere.** A well-chosen problem at the edge of the LLM's competence, where the student catches its mistake, is a powerful psychological intervention. The book's approach of pushing dialogues into unknown territory does exactly this.
4. **Shift identity from "producer" to "author and judge".** The student is the one who decides what problem matters, what counts as a solution and whether it is correct.
5. **Teach entrepreneurship and agency.** If the tool lowers the cost of building things, students who can identify problems worth solving gain leverage.

The negative feeling can become a motivation: the students who learn to work *with* the technology, critically, will be the ones least threatened by it.


## Prompt 9

**Zvi:** Another problem is the social aspect of learning with LLM. Before the LLM revolution, humans tended to learn in groups. This allowed them to form new friendships. Since learning is a slow process, it allows friendships to evolve slowly. Now there is no need for social companions; the LLM can replace them, generating isolation.

**Claude:**

That's a serious concern. Learning together has always been one of the main ways people form relationships, and the loss isn't easy to replace.

**What group learning provided**

- *Friendships formed through shared struggle.* Solving a hard problem set together at 2 a.m. builds bonds that last decades. The slowness of learning is what gives friendships time to grow.
- *Belonging and identity.* Being part of a study group or a lab makes a student feel like "one of the people who do physics", which sustains motivation (the relatedness need).
- *Peer explanation.* Explaining to a friend is one of the most effective ways to learn, and being explained to by someone at your own level is often clearer than an expert explanation.
- *Professional networks.* Classmates become collaborators, co-founders and colleagues.

**How the LLM threatens this**

The LLM is always available, never impatient, and never judges. For a shy student, it is easier to ask the LLM than a classmate. The incentive to form a study group weakens. Learning becomes private and fast, and the slow, social process that formed friendships disappears. Putnam's *Bowling Alone* documented a long decline in American community life before AI; LLM-based learning could accelerate a similar pattern within universities.

**What can be done**

1. **Design for interdependence.** Group projects where each member holds a different piece of the problem, so that no single student with an LLM can do the whole thing. Johnson and Johnson's research on cooperative learning shows that structured interdependence, not merely sitting together, is what produces both learning and relationships.
2. **Share dialogues.** Students bring their LLM conversations to class and critique each other's: who asked better questions, who caught an error. The private dialogue becomes a public object.
3. **Make the physical classroom the place for what the LLM can't do:** debate, critique, collaborative problem-solving, presentation.
4. **Use the LLM as a member of the group, not a replacement for it.** A team of students and one LLM working on a problem too hard for any of them alone.

The deeper point is that a university's value was never only information transfer. If information becomes free, the social function of learning becomes more important, and institutions need to invest in it deliberately.


## Prompt 10

**Zvi:** What about debates? For example, a debate team of three students with an LLM competes against other teams. Can this help to solve the isolation problem?

**Claude:**

Yes, I think debates are a good fit, because they turn the LLM into a shared tool inside a social structure instead of a private substitute for one.

**Why debates help with isolation**

- *Interdependence.* A team of three must coordinate: divide the research, agree on a strategy, prepare rebuttals. That requires talking to each other, not only to the LLM.
- *Shared stakes.* Competing against other teams creates group identity and loyalty, the "us" that study groups used to provide.
- *Public performance.* The final event happens in person, in real time, where the LLM can help prepare but cannot speak for you.

**Why debates help with learning**

- *Argumentation is how humans reason best.* Mercier and Sperber's argumentative theory proposes that human reasoning evolved for producing and evaluating arguments in a social setting. People are much better at finding flaws in others' arguments than in their own, which is the separation of powers again.
- *The LLM can't be trusted blindly.* If both teams use LLMs, each team has a strong incentive to catch the other's errors and hallucinations. Verification becomes a competitive skill.
- *Steelmanning.* Teams must anticipate the opponent's best arguments, which the LLM can help generate, so students meet the strongest version of the other side.

**A possible format**

1. Each team gets the same LLM and the same time limit to prepare a position on a technical question, for example "Is this conjecture true?" or "Which algorithm is better for this problem?"
2. Teams submit their LLM dialogues along with their arguments.
3. In the live round, teams present, then cross-examine: ask the other team to justify a specific step without the LLM.
4. Judges score both the argument and the quality of verification: points for catching the opponent's unverified or false claims.

**Cautions**

Debate can reward rhetoric over truth. Including a round where judges check claims against sources, and penalizing confident errors, keeps the focus on correctness. In mathematics, a "debate" can be framed as proof versus counterexample, which keeps it honest.


## Prompt 11

**Zvi:** In my opinion, the main problem is motivation. How is it possible to increase the students' motivation in the new pedagogical structure?

**Claude:**

I agree that motivation is central. A student who wants to understand will use the LLM to go deeper; a student who wants only the grade will use it to skip the work. The same tool amplifies whichever motive is already there.

Self-determination theory gives a useful structure for raising motivation in the new setting:

**1. Autonomy: let students choose the problem.**
When students pick the direction, for example a variation of a game or a question that comes from their own curiosity, the work belongs to them. The LLM makes this feasible at scale, because each student can have a different problem and still get support. Assigning the same textbook exercise to everyone invites outsourcing; assigning "invent a variant of Nim and find where the LLM's knowledge ends" invites ownership.

**2. Competence: give students wins the LLM couldn't hand them.**
Motivation grows from the experience of mastering something hard. If the LLM solves everything instantly, that experience disappears. Problems at the boundary of the LLM's knowledge restore it: the student who catches the LLM's error, or finds a counterexample to its claim, feels genuinely competent. Grading should reward these moments.

**3. Relatedness: make learning social and visible.**
Share dialogues, present findings, work in teams, compete in debates. Students are motivated when their work is seen by people whose opinion matters to them.

**4. Meaning: connect learning to real stakes.**
Projects with real users, real data or research questions whose answer is unknown. An open question is more motivating than a solved exercise, because the student might discover something.

**5. Change what is assessed.**
If the assessment measures only final answers, the rational strategy is to let the LLM produce them. If it measures questions asked, errors detected, conjectures formulated and verified, the rational strategy becomes learning. Students respond to incentives; redesigning assessment is the most direct lever on motivation.

**6. Model curiosity.**
Teachers who show their own dialogues with an LLM, including their mistakes and dead ends, demonstrate that the goal is exploration, not performance. The book itself does this, which is one of its strengths.

In short: motivation rises when the task belongs to the student, is hard in a way they can overcome, is shared with others, and might lead somewhere new. The LLM can serve all four, if the course is designed so that it serves them and doesn't replace them.
