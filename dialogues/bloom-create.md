# Create

*Bloom's Taxonomy — Translating the Taxonomy into Our Learning Model*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** In the simplex model of learning, is it possible for the learner to create without changing all three vertices $`\mathcal{L}`$, $`\mathcal{U}`$, and $`\mathcal{D}`$?

**Claude:**

I think so, yes. Creation requires changing more than the learner, but not necessarily all three vertices. Let me separate cases.

**What must change.** For something to count as creation rather than private understanding, the learner must produce something that wasn't in the discourse before. So at least $`\mathcal{L}`$ and $`\mathcal{D}`$ change: the learner has a new idea, and the idea enters the shared discourse as a paper, a design, a proof, a work of art or a program.

**What need not change: the universe.**
- A mathematician who proves a new theorem changes the discourse (mathematical knowledge) and their own understanding, but the mathematical universe, the structure in which the theorem was always true, doesn't change. On a Platonist view, the theorem was discovered, not made.
- A historian who proposes a new interpretation of the past changes the discourse, but not the past itself.

**When the universe does change.**
- *Engineering and technology:* building a bridge, a machine or a new material changes the physical world. Invention changes $`\mathcal{U}`$, at least the part of it accessible to humans.
- *Art and social creation:* a new artwork, institution or law adds something to the social world.
- *Changing humanity's access:* even a pure discovery, such as general relativity, changes the universe "for humans" by making new phenomena observable and new technologies possible.

**So a classification:**
| Kind of creation | Changes |
|---|---|
| Private discovery (rediscovering a known result) | $`\mathcal{L}`$ only, which is learning, not creation in the social sense |
| Discovery (new theorem, new interpretation) | $`\mathcal{L}`$ and $`\mathcal{D}`$ |
| Invention (new device, artwork, institution) | $`\mathcal{L}`$, $`\mathcal{D}`$ and $`\mathcal{U}`$ |

So yes, the learner can create without changing $`\mathcal{U}`$: discovery changes the learner and the discourse; invention also changes the universe.

![A six-level pyramid with the level "create" highlighted in orange and a note beside it.](fig/bloom-create-p01-1.svg)

*Figure 1. Bloom's revised taxonomy (remember, understand, apply, analyze, evaluate, create), with the level discussed in this dialogue highlighted and the reading of it proposed in the user's prompts.*


## Prompt 2

**Zvi:** According to your suggestion, creativity needs to change only two out of three components in the simplex model of learning.

**Claude:**

Yes, that's the minimum I'd propose: creation requires changing at least two vertices, the learner and the discourse, and invention changes the third as well.

The reasoning: if only the learner changes, it's learning, even if the learner's insight feels new to them (a student who independently rediscovers the Pythagorean theorem has learned creatively, but hasn't created in the social sense). If the discourse changes without the learner changing, that's transmission: someone else's creation passing through, or a copy. Creation needs both: a change inside a learner that then extends the shared discourse.

**Two refinements**
1. **"Two out of three" isn't any two.** A change in $`\mathcal{L}`$ and $`\mathcal{U}`$ without $`\mathcal{D}`$, for example a craftsman who builds an ingenious device but never communicates how, is a real creation in the world, but it doesn't enter the shared knowledge. Historically, many such inventions were lost and reinvented. So perhaps creation in the full sense requires $`\mathcal{D}`$, and the second vertex can be either $`\mathcal{L}`$ or $`\mathcal{U}`$. In practice $`\mathcal{L}`$ always changes, since the creator learns from creating.
2. **Degrees of creativity.** Margaret Boden distinguishes *P-creativity* (psychologically new to the individual) from *H-creativity* (historically new). In the simplex model, P-creativity is a change in $`\mathcal{L}`$ that feels like creation from the inside; H-creativity is a change that propagates to $`\mathcal{D}`$. That matches the two-vertex criterion neatly.

So I'd state the criterion as: *creation is a change in the learner that propagates to the discourse; invention is creation that also changes the universe.*

![Triangle with L and D highlighted in orange and U in light blue, with an explanation beside it.](fig/bloom-create-p02-1.svg)

*Figure 2. One reading of the suggestion discussed in prompt 2: creating changes two of the three components of the learning simplex, here the learner (new understanding) and the discourse (a new text, theory or work), while the universe may remain as it was. Prompt 3 tests this against du Sautoy's criteria for creativity.*


## Prompt 3

**Zvi:** What about Marcus du Sautoy's claim that creativity has to have all the following elements:

-  novelty;

-  value;

-  surprise?

I think that whether something is creative depends on perspective. A person who claims that something is creative feels that all three elements of the simplex model of learning have changed for them.

**Claude:**

Du Sautoy's three criteria come from Margaret Boden, whose definition of creativity is an idea or artifact that is new, surprising and valuable. Your reading in terms of perspective is a good way to connect them to the simplex model.

**Mapping the three criteria onto the simplex**
- **Novelty** is a change in the discourse $`\mathcal{D}`$: something new enters what was known. Relative to an individual, novelty is a change in their $`\mathcal{L}`$ (Boden's P-creativity); relative to humanity, in $`\mathcal{D}`$ (H-creativity).
- **Value** is a judgment about the relation between the new thing and the universe $`\mathcal{U}`$ (does it work, does it explain, does it matter?) and about its place in the discourse (does it solve a recognized problem?).
- **Surprise** is a change in the observer $`\mathcal{L}`$: the new thing violates their expectations. Surprise is inherently relative to someone's model.

So each criterion corresponds to a different vertex, and your proposal follows: *an observer judges something creative when, for them, all three vertices change*: their own model is surprised ($`\mathcal{L}`$), the discourse they know gains something new ($`\mathcal{D}`$), and their picture of the universe gains value or possibility ($`\mathcal{U}`$).

**Perspective-dependence.** I agree that creativity is observer-relative in this sense. The same work can be:
- creative for a novice (all three change for them),
- derivative for an expert (who already knew the idea: nothing changes in their $`\mathcal{D}`$, and they're not surprised),
- creative again for a historian who sees it as the first instance in its time.

**One caution.** If creativity is entirely perspective-dependent, we lose the ability to say that Einstein was more creative than a student rediscovering relativity. A way to keep both: define creativity relative to an observer, and then define *historical* creativity as creativity relative to the most informed observer at the time, the whole discourse. That keeps your perspectival insight and still allows comparison.

**And LLMs?** An LLM can produce outputs that are novel and surprising to a user. Whether they're valuable, and whether they're novel relative to the discourse, is exactly what the user must evaluate, which brings us back to evaluation as the stage just below creation.
