# What Is Necessary for Learning?

*Learning and Other Fields — What Is Necessary for Learning?*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain the connection between the principle of the scientific method and the principle of learning? I want your answer to include human learning as well as machine learning.

**Claude:**

The scientific method and learning are, at bottom, the same loop: form a model, use it to predict, compare the prediction with reality, and revise the model when they disagree. Science is learning done collectively, slowly and in public; individual learning is science done privately and quickly.

**The shared structure**

| Step | Scientific method | Human learning | Machine learning |
|---|---|---|---|
| Prior | Existing theory | What the student already believes | Architecture and inductive bias |
| Data | Observations, experiments | Examples, exercises, experience | Training set |
| Model | Hypothesis | Mental model, intuition | Fitted parameters |
| Test | Prediction on new experiments | Solving a problem not seen before | Held-out test set |
| Revision | Falsification, new theory | "Aha", correcting a misconception | Retraining, changing the architecture |

**Where they differ**

- *Who chooses the data.* A scientist designs experiments to embarrass a theory (Popper's point: seek refutation, not confirmation). Students usually receive data chosen by a teacher, and machine-learning models receive whatever data they are given. The scientist's habit of *actively looking for the case that breaks the model* is the most valuable thing a student can borrow from science.
- *What counts as success.* Machine learning measures success by prediction error. Science also values explanation, simplicity and unification: Newton's laws are prized not only because they predict, but because one model covers falling apples and planets. Human understanding is closer to science here.
- *Revolutions.* Kuhn showed that science does not only accumulate; occasionally it replaces its whole framework. Students experience this too, for example when they move from Newtonian intuition to relativity, or from "multiplication makes things bigger" to fractions. Most machine-learning systems have no equivalent: they adjust parameters but do not reconceive the problem.

**A principle that covers all three**

Learning has happened when a system performs well on cases it did not use to build its model, and when it can say how it would know it was wrong. The first half is the machine-learning criterion (generalization); the second half is the scientific one (falsifiability). A student who has both has learned; a student who has only the first may have memorized well.


## Prompt 2

**Zvi:** In machine learning, we split the data into three parts. The first part is used to generate a model. The second part is used to estimate the model and ensure that it didn't overfit the data, and the third part is used to compare different models. Is there a similarity between machine learning and human learning concerning the use of data? In your answer, I'd like you to relate to the philosophy of science and the separation of powers in political theory.

**Claude:**

Yes, and the similarity is deep. The three-way split exists to stop the learner from grading its own homework, which is exactly the problem that separation of powers solves in politics and that the scientific method solves in research.

**Machine learning.** The training set builds the model. The validation set is used to tune choices (architecture, regularization) without touching the final judge. The test set is opened once, at the end, to give an honest estimate of performance. If you peek at the test set while tuning, the estimate becomes optimistic: you have fitted the judge.

**Human learning.** The same three roles exist, though they are rarely named:
- *Training:* worked examples, lectures, reading.
- *Validation:* homework and practice problems, where the student adjusts strategies and gets feedback.
- *Test:* the exam, ideally on problems the student has not seen. When exams repeat old questions, students "train on the test set", and grades stop measuring understanding.

**Philosophy of science.** The analogue is the difference between the data that suggested a hypothesis and the data that tests it. A theory that only explains the observations used to construct it has not been tested; a theory that predicts new observations has. Predictions made in advance (the return of Halley's comet, the bending of starlight in 1919) carry far more weight than explanations made afterwards. Modern preregistration of studies is an explicit attempt to keep the "test set" sealed.

**Separation of powers.** Montesquieu argued that liberty requires that the power that makes laws, the power that executes them and the power that judges disputes not sit in the same hands. Madison's version in *Federalist* No. 51 is that ambition must be made to counteract ambition. Map this onto learning:

| Political branch | Machine learning | Human learning | Science |
|---|---|---|---|
| Legislative (makes rules) | Training: fitting the model | Building understanding | Proposing a theory |
| Judicial (judges independently) | Test set | Independent exam | Replication, peer review |
| Executive (acts) | Deployment, inference | Using knowledge in life | Engineering, applications |

The validation set sits between the legislative and judicial roles, like a committee that reviews a bill before it becomes law.

The common principle is that **whoever produces the model must not be the only one who judges it**. Concentrating these powers produces tyranny in politics, overfitting in machine learning, self-deception in students and pseudoscience in research.

![A bar split into blue training, orange validation and aqua test segments, with the matching steps of the scientific method written below.](fig/shift-necessary-learning-p02-1.svg)

*Figure 1. The parallel drawn in prompt 2: machine learning splits data into a training part (fit the model), a validation part (choose among models) and a test part used once (judge the result), much as science forms hypotheses from observations, refines them by experiment and finally tests them on predictions of new facts.*


## Prompt 3

**Zvi:** Can you analyze the Turing test with respect to the above structure of learning?

**Claude:**

The Turing test fits neatly into this structure, and analyzing it this way shows both what it measures and what it ignores.

**What the test is.** In Turing's imitation game, an interrogator converses by text with a human and a machine and tries to tell which is which. If the interrogator cannot reliably distinguish them, the machine is said to "think" in Turing's operational sense.

**Mapping onto the learning structure**

- *Training:* completely outside the test. Turing does not care how the machine came to behave as it does. In his 1950 paper he does sketch a "child machine" that is educated rather than programmed, but the test itself is silent about learning.
- *Validation:* also absent. There is no stage where the machine is tuned against held-out conversations, at least not as part of the test.
- *Test:* the imitation game is purely a test-set evaluation. Each conversation is new, and the interrogator is an independent judge, which gives the test its strength: it cannot be passed by memorizing a fixed set of questions, because the interrogator invents them on the spot.
- *Executive:* the test is also a kind of deployment, because the machine must perform in an open-ended setting.

**Separation of powers.** The Turing test enforces independence of the judge: the interrogator is not the builder. But it concentrates everything in one judge with one criterion, indistinguishability from a human, which raises problems:

1. *The criterion is human-likeness, not correctness.* A machine that answers arithmetic too quickly or too accurately might fail. The test rewards imitation of human error.
2. *The judge can be fooled.* Systems like ELIZA convinced some users with very shallow tricks. A judge without expertise is a weak test set.
3. *No measure of learning.* A lookup table large enough to cover every conversation would pass, at least in principle (Block's "Blockhead" thought experiment), even though it learns nothing.

So the Turing test is a well-designed exam in one respect, an unseen and adversarial test, and a poor one in another: it judges the final behavior and is blind to the process that produced it.


## Prompt 4

**Zvi:** So the Turing test concerns the end of the learning process and doesn't mention the learning process itself.

**Claude:**

Exactly. The Turing test is a final exam with no curriculum. It evaluates a finished system at a single moment and asks only whether its behavior is indistinguishable from a human's. It says nothing about:

- **How the system acquired its abilities.** A system that was trained, one that was hand-programmed and a giant lookup table are treated alike if their conversations look alike.
- **Whether the system can keep learning.** A human in a conversation learns from it: you can teach them a new word and they will use it five minutes later. The standard test does not check this, though a good interrogator might probe it.
- **The trajectory.** Education cares about the path: how a student moves from misconceptions to understanding, how long it takes, what kind of errors appear along the way. The Turing test is a snapshot.

This matters for the book's argument. If learning is the process, then a test of learning should observe the process. A "learning Turing test" might look like this: the interrogator teaches the system something new during the conversation (a made-up game, a new definition, a small theory) and then checks whether the system can apply it to a novel case, explain it back, and notice when the interrogator later contradicts it. That tests the dynamics of learning, not only its outcome.

Interestingly, Turing anticipated part of this in the last section of his 1950 paper, where he argued that it might be easier to build a machine that simulates a child's mind and then educate it. So he saw learning as the route to intelligence, but he did not build learning into the test.


## Prompt 5

**Zvi:** There is another difference between the Turing test and testing a student in a classroom. While the Turing test is a conversation in which the interrogator can question the human or machine about its answers during the dialogue, in a student exam all the questions are given in advance.

**Claude:**

That's an important difference, and it cuts in favor of the Turing test as a model for assessment.

**The Turing test is adaptive and dialogic.** The interrogator can follow up, ask for clarification, return to an earlier answer and probe inconsistencies. This makes it very hard to bluff: a memorized answer collapses under the second or third "why?". It is close to an oral examination, or a doctoral defense.

**A written exam is fixed in advance.** All questions are set before the student begins, and the examiner cannot react to the answers. This has advantages: fairness (everyone gets the same questions), scalability, and a written record. But it has a structural weakness: it cannot distinguish between a student who understands and a student who has produced the right output by pattern-matching. Every answer is judged in isolation.

**Why this matters now.** A fixed written exam is precisely the format that an LLM can do well, and that a student with an LLM can complete without understanding. The dialogic format is much harder to outsource, because understanding shows itself in the responses to follow-up questions, not in the first answer.

This suggests a few practical changes to assessment:
- Short oral follow-ups after written work: "Explain step 3. What happens if this hypothesis is dropped?"
- Exams where part of the task is to critique a given solution (possibly LLM-generated) that contains an error.
- Assessing the student's own dialogue with an LLM: the questions they asked, where they pushed back, and whether they caught mistakes.

Socrates would recognize this: his method was an interrogation, not a written test. In a sense, the LLM era pushes assessment back toward the Turing-test form: open, adaptive and conversational.


## Prompt 6

**Zvi:** I'd like you to generate an analogy between the political theory of the separation of powers and the process of learning, by both a human and a machine. For example, the executive branch runs the inference in machine learning after the model has been tested and chosen.

**Claude:**

Here's the analogy developed for both kinds of learner.

**The three branches**

| Branch | Role in politics | Machine learning | Human learning |
|---|---|---|---|
| Legislative | Makes the laws | Training: the optimizer adjusts parameters to fit the data, effectively writing the model's "laws" | Building a mental model: reading, practicing, forming rules of thumb and concepts |
| Judicial | Decides whether laws and actions are valid | Evaluation on validation and test data, by a process the trainer does not control | Exams, peer critique, experiments, a teacher, reality itself |
| Executive | Carries out the law | Inference: the chosen, tested model is deployed and makes predictions | Applying knowledge: solving new problems, making decisions, teaching others |

**Checks and balances**

- *The judiciary checks the legislature.* A model that fits the training data perfectly but fails the test set is "struck down", as an unconstitutional law is. For a student, a beautiful theory that fails an exam problem must be revised.
- *The legislature checks the judiciary.* Tests can be bad. If a test set is unrepresentative or an exam rewards memorization, the learner (or the model designer) should challenge the test. Science does this when an experiment is shown to be flawed.
- *The executive provides feedback.* Deployment reveals failures that testing missed: distribution shift in machine learning, real-world problems in human learning. Those failures go back to the legislature as new data.

**Corruption of the separation**

- *Overfitting* is a legislature that writes laws for one particular case.
- *Data leakage* (test data seeping into training) is a judge who is secretly a member of parliament.
- *Teaching to the test* is a captured judiciary: the exam no longer judges independently.
- *Confirmation bias* is a learner who acts as their own and only judge.

**An LLM in this picture.** An LLM can play any of the three roles, and that is both its power and its danger. It can help build the model (explaining), act as judge (checking a solution) and execute (writing code). If the student lets the same LLM do all three, the separation collapses: the LLM explains, then judges its own explanation correct. The healthy structure keeps at least one branch independent of the LLM: the student's own judgment, a formal proof checker, an experiment or a teacher.


## Prompt 7

**Zvi:** How might one test the separation of powers in student learning?

**Claude:**

Here are several ways to test whether the three powers are really separate in a student's learning. Each one checks that the "judge" is independent of the "legislator".

1. **Unseen problems.** Give exam problems that differ structurally, not cosmetically, from the practice problems. If performance drops sharply, the student trained on the test.
2. **Transfer tests.** Ask the student to apply a concept in a different domain: an eigenvalue in a population model rather than in a matrix exercise. Transfer is the human analogue of performance under distribution shift.
3. **Delayed testing.** Test the same material weeks later. Understanding persists; crammed material fades. This separates long-term learning from short-term performance.
4. **Error detection.** Present a solution with a planted mistake, possibly generated by an LLM, and ask the student to find it. A student who can only produce answers, but cannot judge them, has no internal judiciary.
5. **Explaining to a novice.** Ask the student to teach the concept. Gaps in the model show up in explanation: this tests the executive branch.
6. **Process audit.** Ask students to submit their dialogue with the LLM along with the final answer. Did they verify claims? Did they challenge the LLM? Did the LLM both propose and approve the solution? If so, the separation has collapsed.
7. **Self-prediction.** Before an exam, ask students to predict their score on each question. Accurate self-assessment is evidence of an internal judge; systematic overconfidence suggests its absence.

A simple course-level check: compare the correlation between homework scores and exam scores. If homework scores are high and uniform but exam scores vary widely, the homework is being produced by a process (often an LLM) that the exam does not see.


## Prompt 8

**Zvi:** The Jewish religion can also be seen as having a separation of powers, similar to political theory. Can you explain if it is also true for Christianity and Islam? What about polytheistic religions?

**Claude:**

The idea of separated religious powers is a fruitful lens. Here is a brief comparison, with the caveat that each tradition is internally diverse and historically varied.

**Judaism.** The biblical model distributes authority among the king (political rule), the priest (Temple ritual), the prophet (moral critique, often of the king) and the judges and later the sages (interpretation of law). Deuteronomy 16–18 treats these offices in sequence, and the king is explicitly placed under the law. After the destruction of the Second Temple, priestly and royal power disappeared, and the rabbis' interpretive authority became central, but debate itself remained institutionalized: the Talmud preserves minority opinions alongside majority rulings.

**Christianity.** Here the key separation is between spiritual and temporal power: "Render unto Caesar the things that are Caesar's, and unto God the things that are God's." Pope Gelasius I formulated the doctrine of two powers in 494, and medieval Europe was shaped by struggles between popes and emperors, such as the Investiture Controversy. Within the church, Catholic tradition concentrated authority in the papacy and councils, while the Reformation decentralized interpretation, in principle to every reader of scripture.

**Islam.** In classical theory the caliph held political authority, but legal interpretation was largely in the hands of independent scholars (the ulama) and the schools of law that formed around them, not of the state. Historians such as Wael Hallaq argue that this made the jurists a check on rulers, functioning somewhat like an independent judiciary. Later, and especially in modern states, the balance shifted in different ways.

**Polytheistic religions.** Here the separation is often built into the divine world itself. Georges Dumézil argued that many Indo-European mythologies divide the gods into three functions: sovereignty and law, war, and fertility and production (for example, Mitra-Varuna, Indra and the Ashvins in Vedic India). Power is distributed among gods who check and compete with one another, and different priesthoods served them.

**The connection to learning.** In each case, a tradition that endures distinguishes between those who *hold* power, those who *interpret* the rules and those who *criticize* both. That is the same tripartite structure we found in learning: building the model, judging it and acting on it. The prophet who criticizes the king is the test set that the king does not control.


## Prompt 9

**Zvi:** What about music?

**Claude:**

Music is a lovely example, because the separation of roles is visible in the institutions of Western classical music, and it partly dissolves in other traditions.

**The classical separation**

- *Composer: legislator.* Writes the score, which fixes the "laws" of the piece: notes, rhythm, structure.
- *Performer and conductor: executive.* Brings the law to life, interpreting it in real time. Two performances of the same score can differ enormously, as two administrations can apply the same law differently.
- *Critic, audience, competition jury and posterity: judiciary.* They judge both the composition and the performance. Beethoven's late quartets were judged harshly at first and vindicated later.

**Checks and balances**

The performer checks the composer: some scores prove unplayable or ineffective in practice and are revised. The critic checks both. The audience, through attendance and attention, ultimately decides what survives.

**Where the separation dissolves**

In jazz improvisation, many folk traditions, and much popular music, the composer and performer are the same person in the same moment. Christopher Small's idea of "musicking" treats music as an activity in which all participants take part, not a fixed work passed from composer to listener.

**For learning**

Practice in music is a clean model of the three powers within one person. A musician builds a technique (legislative), plays (executive) and listens back critically to recordings (judicial). Good teachers insist on that last step because players cannot hear themselves accurately while playing: the executive cannot be its own judge in the moment. That is exactly why a student needs an independent check, whether a recording, a teacher or an LLM used as a critic and not as a co-author.


## Prompt 10

**Zvi:** What about fights? Fights have exactly the opposite tendency: toward concentration.

**Claude:**

Yes, conflict is the counter-case, and it sharpens the analogy.

In combat, the advantage goes to whoever can decide and act fastest with the most concentrated force. Clausewitz made concentration a central principle: be very strong, first in general, then at the decisive point. Separation of powers slows things down, by design, because deliberation, review and veto take time. In war or a fistfight, that delay can be fatal. This is why even democracies concentrate power in emergencies: commanders-in-chief, martial law, emergency decrees. The danger, as history shows, is that concentrated power, once granted, is hard to give back.

This gives a useful framing for learning:

- **Learning is a peaceful process, not a fight.** It benefits from separation because its goal is accuracy over time, not speed in the moment. A student who treats every exam as a fight to be won quickly is pushed toward concentration: memorize, perform, move on.
- **Sometimes learning has a combat phase.** During an exam, a competition or a timed coding interview, you do need concentration: fast, decisive use of what you know without second-guessing. But that phase relies on the earlier, slower, separated phase having built a reliable model.
- **The LLM pushes toward concentration.** It gives an immediate answer, which is the fighting style applied to learning. That's efficient when you already understand, and harmful when you don't, because it skips the review stage.

So we have a nice dialectic: separation of powers suits processes whose goal is truth and legitimacy over time (law, science, learning); concentration suits processes whose goal is winning in the moment (war, fights, emergencies). A good learner knows which mode they are in, and does not mistake the speed of combat for the depth of understanding.
