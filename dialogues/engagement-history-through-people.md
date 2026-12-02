# History Through People

*Engagement — Example: History Through People*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Who are the main historical figures who contributed to the development of recursion, from antiquity to the 20th century?

(Create a timeline or biographical map from Euclid, Pāṇini, and Fibonacci to Gödel, Church, and Turing.)

**Claude:**

Here's a timeline of the main contributors to the idea of recursion, from antiquity to the twentieth century. Dates for ancient figures are approximate.

| When | Who | Contribution |
|---|---|---|
| c. 300 BCE | **Euclid** | The algorithm for the greatest common divisor in *Elements* VII.1–2: a problem reduced to a smaller instance of itself. |
| c. 4th century BCE | **Pāṇini** | The *Aṣṭādhyāyī*, a generative grammar of Sanskrit with nearly 4,000 rules, in which rules apply to the outputs of other rules. |
| c. 2nd century BCE – 12th century CE | **Piṅgala, Virahāṅka, Hemacandra** | Indian prosodists who counted rhythmic patterns and found the sequence later named after Fibonacci. |
| 1202 | **Fibonacci** (Leonardo of Pisa) | The rabbit problem in *Liber Abaci*: $`F_{n}=F_{n-1}+F_{n-2}`$. |
| 1654 (published 1665) | **Blaise Pascal** | *Traité du triangle arithmétique*: the triangle defined recursively, and one of the first explicit uses of mathematical induction. |
| 1861 | **Hermann Grassmann** | Recursive definitions of addition and multiplication of natural numbers. |
| 1888 | **Richard Dedekind** | *Was sind und was sollen die Zahlen?*: the recursion theorem, justifying definition by recursion. |
| 1889 | **Giuseppe Peano** | Axioms for the natural numbers, including induction. |
| 1923 | **Thoralf Skolem** | Primitive recursive arithmetic. |
| 1928 | **Wilhelm Ackermann** | A total computable function that is not primitive recursive. |
| 1931 | **Kurt Gödel** | Primitive recursive functions as the tool for arithmetizing syntax in the incompleteness theorems; in 1934, with Herbrand's suggestion, general recursive functions. |
| 1936 | **Alonzo Church, Stephen Kleene, Alan Turing, Emil Post** | Equivalent formalizations of effective computability: λ-calculus, μ-recursive functions, Turing machines, Post systems. Kleene's recursion theorem followed in 1938. |
| 1951 | **Rózsa Péter** | *Rekursive Funktionen*, the first monograph on recursive function theory. |
| 1957 | **Noam Chomsky** | *Syntactic Structures*: recursive generative grammar for natural language. |
| 1960 | **John McCarthy** | LISP, a programming language built on recursive functions. |

A biographical map would show three lines that converge in the 1930s: an *arithmetical* line (Euclid, Fibonacci, Pascal, Dedekind, Peano), a *linguistic* line (Pāṇini, Chomsky) and a *logical* line (Gödel, Church, Turing, Kleene, Péter), with computer science (McCarthy) taking recursion into programming.

This list is necessarily partial; it's a good starting point to check against sources and extend.

![Vertical timeline of 14 entries from the 4th century BCE to 1960.](fig/engagement-history-through-people-p01-1.svg)

*Figure 1. The contributors to recursion listed in the dialogue, in chronological order (dates for ancient figures are approximate), from ancient grammar and algorithms through the nineteenth-century foundations and the 1930s theory of computability to programming languages.*


## Prompt 2

**Zvi:** How does Euclid’s algorithm exemplify an early recursive process?

(Analyze how his GCD algorithm works recursively.)

**Claude:**

Euclid's algorithm for the greatest common divisor reduces a problem to a smaller instance of the same problem until it reaches a trivial case, which is the essence of recursion.

**Euclid's version** (*Elements* VII, Propositions 1–2) uses repeated subtraction, sometimes called anthyphairesis: subtract the smaller number from the larger, repeatedly, until the two are equal; that number is the greatest common measure. In modern form, using division with remainder:
```math
\gcd(a,b)=\begin{cases}a & \text{if } b=0,\\ \gcd(b,\ a\bmod b) & \text{otherwise.}\end{cases}
```

**Why it's recursive**
- **Base case:** $`\gcd(a,0)=a`$.
- **Recursive step:** the problem $`(a,b)`$ is replaced by $`(b,a\bmod b)`$, and any common divisor of $`a`$ and $`b`$ is a common divisor of $`b`$ and $`a\bmod b`$, and conversely. So the answer is unchanged.
- **Termination:** the second argument strictly decreases ($`0\le a\bmod b< b`$), so the process must stop: a well-founded descent.

**Example.**
```math
\gcd(252,105)=\gcd(105,42)=\gcd(42,21)=\gcd(21,0)=21.
```

**In code**
```python
def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)
```

**Why it matters historically.** Euclid's proof that the procedure works already contains the three ingredients of a recursive definition: a reduction step that preserves the answer, a measure that decreases, and a base case. The number of steps is at most proportional to the number of digits of the smaller number (Lamé, 1844, proved a bound using Fibonacci numbers), which makes it one of the oldest algorithms with a known complexity analysis.


## Prompt 3

**Zvi:** What was the role of Fibonacci in formalizing recursive relations in Western mathematics? (Explore the origin and recursive structure of the Fibonacci sequence.)

**Claude:**

Fibonacci's role was to bring a recursively defined sequence into Western mathematics through a memorable problem. The deeper formalization of recursion came much later.

**The problem.** In *Liber Abaci* (1202), Leonardo of Pisa asked how many pairs of rabbits there will be after a year, starting from one pair, if each pair produces a new pair every month from its second month on. The number of pairs in month $`n`$ satisfies
```math
F_n=F_{n-1}+F_{n-2},\qquad F_1=F_2=1,
```
giving $`1,1,2,3,5,8,13,\dots`$, with 377 pairs after a year in his counting.

**Its recursive structure.** Each term depends on the two previous ones: a second-order recurrence. Two initial values are needed, not one. The recursion has a direct combinatorial meaning: pairs alive this month are the pairs alive last month, plus the newborns, who are as many as the pairs alive two months ago.

**What Fibonacci did and didn't do.** Fibonacci stated the rule and computed the terms. He did not study the sequence's properties systematically; the sequence was named after him only in the nineteenth century, by Édouard Lucas. The same sequence had appeared centuries earlier in Indian prosody (Piṅgala, Virahāṅka, Hemacandra), counting rhythms made of short and long syllables.

**Later development.** Kepler noted that ratios of consecutive terms approach the golden ratio. In the eighteenth century, de Moivre and others found the closed form
```math
F_n=\frac{\varphi^n-\psi^n}{\sqrt5},\qquad \varphi=\frac{1+\sqrt5}{2},\ \psi=\frac{1-\sqrt5}{2},
```
named after Binet, who published it in 1843. This illustrates a recurring theme: a recursion can sometimes be "solved", replacing step-by-step computation with a formula.

**Why it matters for learning.** Fibonacci's sequence is often the first recursion students meet, and it also shows a classic pitfall: the naive recursive program recomputes the same values exponentially many times, while memoization or iteration runs in linear time. That's a good entry point to dynamic programming.


## Prompt 4

**Zvi:** In what ways did Pāṇini’s grammar anticipate modern recursive formal systems?

(Compare his linguistic rules with modern formal grammars.)

**Claude:**

Pāṇini's grammar anticipated several features of modern formal systems, though we should be careful not to read modern concepts into it too directly.

**The *Aṣṭādhyāyī*.** Composed around the fourth century BCE, it describes Sanskrit with nearly 4,000 short rules (sūtras), together with lists of roots and sound classes. From roots and affixes, the rules generate correct words and sentences.

**Features that resemble modern formal grammars**
1. **Generativity.** The grammar doesn't list words; it generates them from a finite set of rules. That's the central idea of Chomsky's generative grammar.
2. **Rewriting rules.** Many rules have the form "in context $`X\_Y`$, replace $`A`$ by $`B`$", which is close to context-sensitive rewriting rules in formal language theory.
3. **Rules applying to outputs of rules.** Derivations proceed by repeated application of rules to intermediate forms, which is recursive application.
4. **Metarules.** The grammar includes rules about how to apply rules: conflict resolution (which rule wins when two apply), and conventions on scope and order. These anticipate the ordering and priority mechanisms of formal systems.
5. **Economy of notation.** Abbreviations like the *pratyāhāra* (naming a class of sounds by its first and last member) are compressions similar to character classes in modern notation.

**The Backus connection.** The notation used to define programming-language syntax, Backus–Naur form, has been compared to Pāṇini's: in 1967 Peter Ingerman proposed calling it "Pāṇini–Backus form" in recognition of the similarity.

**A caution.** Pāṇini's goal was to describe one language precisely, not to define a general theory of formal languages, and scholars debate how much genuine recursion (in the sense of unbounded self-embedding) the system contains. The fair statement is that the *Aṣṭādhyāyī* is a remarkably sophisticated generative rule system, and many of its techniques reappear in formal grammars two thousand years later.


## Prompt 5

**Zvi:** How did Blaise Pascal contribute to recursive ideas in combinatorics and probability?

(Use Pascal’s Triangle as an entry point to recursive definitions.)

**Claude:**

Pascal contributed in two ways: the arithmetic triangle, which is defined recursively, and an explicit use of mathematical induction to prove its properties.

**The triangle.** In *Traité du triangle arithmétique* (written around 1654, published in 1665), Pascal organized the numbers now called binomial coefficients in a triangle where each entry is the sum of the two above it:
```math
\binom{n}{k}=\binom{n-1}{k-1}+\binom{n-1}{k},\qquad \binom{n}{0}=\binom{n}{n}=1 .
```
The triangle was known much earlier, to Indian, Persian and Chinese mathematicians (Piṅgala, al-Karaji, Omar Khayyam, Yang Hui, Zhu Shijie), but Pascal's treatise studied it systematically.

**Induction.** To prove properties of the triangle, Pascal used an argument with two parts: a property holds in the first row, and if it holds in one row it holds in the next. This is one of the clearest early statements of mathematical induction (earlier traces exist, for example in al-Karaji and in Francesco Maurolico in 1575).

**Probability.** In his 1654 correspondence with Fermat on the "problem of points" (how to divide stakes fairly when a game is interrupted), Pascal computed the value of a game position from the values of the positions that can follow it. This is recursion on game states: the expected value at a position is the average of the values one step later. It's the ancestor of backward induction in game theory and of dynamic programming.

**Why the triangle is a good entry point.**
- It shows a recursive definition, a combinatorial meaning (the number of ways to choose $`k`$ objects from $`n`$) and a closed formula $`\frac{n!}{k!(n-k)!}`$, three views of the same object.
- It shows the efficiency issue: computing $`\binom{n}{k}`$ by naive recursion takes exponential time; filling the triangle row by row takes about $`nk`$ steps.
- It connects recursion and induction directly: the recursive definition and the induction proof have the same shape.


## Prompt 6

**Zvi:** How did Gödel, Church, Turing, and Kleene formalize recursion in mathematical logic and computability?

(Trace the shift from intuitive to formal recursion.)

**Claude:**

Between 1931 and 1936, logicians turned the informal idea of a recursive definition into precise mathematical theories of computation, and discovered that several very different-looking definitions describe the same class of functions.

**1. Gödel (1931): primitive recursion.** To prove his incompleteness theorems, Gödel needed to express syntactic notions (formula, proof) as arithmetical functions. He used what are now called *primitive recursive functions*: built from zero, successor and projections by composition and primitive recursion:
```math
h(x,0)=f(x),\qquad h(x,y+1)=g\big(x,y,h(x,y)\big).
```
These are all total and computable, but Ackermann's function (1928) showed they don't capture all computable functions.

**2. Herbrand–Gödel (1934): general recursion.** Following a suggestion by Herbrand, Gödel defined general recursive functions through systems of equations, allowing more general recursive definitions.

**3. Church (1936): λ-calculus.** Church proposed that the effectively calculable functions are exactly those definable in his λ-calculus, where recursion is achieved through self-application (fixed-point combinators). He used this to show that the *Entscheidungsproblem* has no solution.

**4. Kleene (1936): μ-recursion.** Kleene added the minimization operator: $`\mu y\,[f(x,y)=0]`$, "the least $`y`$ with $`f(x,y)=0`$", which may be undefined. This gives *partial* recursive functions, equivalent to Church's and Herbrand–Gödel's. His recursion theorem (1938) shows that programs can refer to their own code.

**5. Turing (1936): machines.** Turing defined computation through an idealized machine and gave a philosophical analysis of what a human computer does. He proved the equivalence of his machines with λ-definability.

**The shift.** Before, recursion was a style of definition, justified case by case (Dedekind's recursion theorem justified primitive recursion on $`\mathbb{N}`$). After, recursion became the *definition of computability itself*. The Church–Turing thesis, that these equivalent models capture all effectively computable functions, isn't a theorem but has been supported by every model proposed since. Rózsa Péter's 1951 monograph consolidated recursive function theory as a field.


## Prompt 7

**Zvi:** What role did Noam Chomsky play in framing recursion as a fundamental property of human language?

(Discuss linguistic recursion and universal grammar.)

**Claude:**

Chomsky made recursion central to the scientific study of language, first as a formal property of grammars and later as a candidate for the core of the human language faculty.

**1957: generative grammar.** In *Syntactic Structures*, Chomsky argued that a grammar is a finite system of rules generating infinitely many sentences, and that some rules must be recursive, allowing a phrase to contain a phrase of the same type:
- "the cat [that chased the rat [that ate the cheese]] ran away" (relative clauses within relative clauses);
- "John said [that Mary thinks [that Bill left]]" (sentences within sentences).
He showed that finite-state models can't capture certain dependencies of this kind, so richer, phrase-structure and transformational grammars are needed. This work also founded the Chomsky hierarchy of formal languages.

**Universal grammar.** Chomsky proposed that humans have an innate language faculty with universal principles, and that children's rapid acquisition reflects this endowment.

**2002: recursion as the core.** In an influential paper, Hauser, Chomsky and Fitch distinguished the faculty of language in a broad sense (shared with other species: perception, articulation, concepts) from the faculty in the narrow sense, and hypothesized that the narrow faculty consists only of recursion: the capacity to combine elements into hierarchical structures without bound. In the later Minimalist Program, the basic operation is called Merge.

**Controversy.** Daniel Everett argued (2005) that the Amazonian language Pirahã lacks recursive embedding, which would challenge the claim that recursion is universal. His analysis is disputed, and the debate continues about whether recursion is a property of every language, a capacity available to every speaker, or something else. Others ask whether recursion is specific to language or shared with other cognitive domains such as navigation, music and planning.

**Why it matters here.** Chomsky's work linked recursion in logic and computation with recursion in the human mind, which is the bridge between the mathematical history and the question of how humans and machines learn language.


## Prompt 8

**Zvi:** What is the difference between primitive recursion and general recursion in logic and computation?

(Illustrate with examples from recursive functions and Turing machines.)

**Claude:**

**Primitive recursion** builds new functions only by recursion on one argument that decreases by one each step, starting from basic functions. Every primitive recursive function is total (always terminates), and the number of steps can be bounded in advance.

**General recursion** (μ-recursion, or arbitrary recursive programs) allows unbounded search, or recursive calls with arbitrary arguments. Functions defined this way may be partial: some computations never terminate.

**Formally.** Primitive recursive functions are closed under composition and the schema
```math
h(\vec{x},0)=f(\vec{x}),\qquad h(\vec{x},y+1)=g\big(\vec{x},y,h(\vec{x},y)\big).
```
General recursive (partial recursive) functions add minimization:
```math
\mu y\,[\,f(\vec{x},y)=0\,],
```
"the least $`y`$ such that $`f(\vec{x},y)=0`$", undefined if there's none.

**Examples**
- *Primitive recursive:* addition, multiplication, exponentiation, factorial, "is $`n`$ prime?", the $`n`$th prime. Almost every function used in everyday mathematics.
- *Recursive but not primitive recursive:* the Ackermann function\
$`\displaystyle A(0,n)=n+1,\quad A(m+1,0)=A(m,1),\quad A(m+1,n+1)=A\big(m,A(m+1,n)\big).`$\
It's total and computable, but it grows faster than any primitive recursive function: $`A(4,2)=2^{65536}-3`$. Its recursion is nested, which primitive recursion can't express.
- *Partial recursive, not total:* "search for a counterexample to Goldbach's conjecture and output it": defined by minimization, it halts only if a counterexample exists.

**In terms of Turing machines.** Partial recursive functions are exactly the functions computed by Turing machines (which may not halt). Primitive recursive functions correspond to programs with only bounded loops, `for i in range(n)` where $`n`$ is fixed before the loop starts, and no `while` loops. This is the "LOOP" language of Meyer and Ritchie (1967).

**Why the distinction matters.** Primitive recursion guarantees termination, which makes it safe for proof assistants and for verified programs. General recursion gives full computational power, but at the price of undecidable termination (the halting problem).


## Prompt 9

**Zvi:** How does recursion relate to induction in mathematics?

(Explain how recursive definitions and inductive proofs are structurally linked.)

**Claude:**

Recursion and induction are two sides of the same structure: recursion *defines* a function on an inductively generated set, and induction *proves* properties about it. They have the same shape.

**The natural numbers.** $`\mathbb{N}`$ is generated by $`0`$ and the successor $`S`$. Correspondingly:
- **Recursion:** to define $`f:\mathbb{N}\to A`$, give $`f(0)`$ and a rule for $`f(n+1)`$ in terms of $`f(n)`$.
- **Induction:** to prove $`P(n)`$ for all $`n`$, prove $`P(0)`$ and that $`P(n)`$ implies $`P(n+1)`$.

**Example.** Define $`s(n)=\sum_{i=1}^n i`$ recursively by $`s(0)=0`$, $`s(n+1)=s(n)+(n+1)`$. Prove $`s(n)=\frac{n(n+1)}{2}`$ by induction:
- base: $`s(0)=0=\frac{0\cdot1}{2}`$;
- step: if $`s(n)=\frac{n(n+1)}{2}`$, then $`s(n+1)=\frac{n(n+1)}{2}+(n+1)=\frac{(n+1)(n+2)}{2}`$.

The proof follows the definition step for step: each case of the recursion becomes a case of the induction.

**Why they're linked.** Dedekind's recursion theorem (1888) shows that recursion on $`\mathbb{N}`$ is justified *by* induction: one proves by induction that the recursive equations have exactly one solution. Conversely, induction can be seen as a special case of recursion: a proof of $`\forall n\,P(n)`$ is a recursively defined function giving, for each $`n`$, a proof of $`P(n)`$. This is literally true in type theory, where under the Curry–Howard correspondence induction proofs *are* recursive programs. In Lean, the same keyword `induction` (or pattern matching with recursive calls) builds both.

**Beyond numbers.** The same correspondence holds for any inductively defined structure: lists, trees, formulas, programs. Structural recursion on trees pairs with structural induction on trees. In general: every inductive definition of a set comes with a recursion principle and an induction principle, generated by the same constructors.


## Prompt 10

**Zvi:** What are the necessary components of a well-defined recursive function?

(Discuss base case, recursive step, and termination.)

**Claude:**

A well-defined recursive function needs three components, and each prevents a different failure.

**1. Base case(s).** One or more inputs for which the value is given directly, without recursion.
- Factorial: $`0!=1`$.
- Fibonacci: $`F_0=0`$, $`F_1=1`$ (a second-order recursion needs two).
- Without a base case, the recursion never stops: every call makes another call.

**2. Recursive step.** A rule giving the value at an input in terms of values at "smaller" inputs.
- $`n!=n\cdot(n-1)!`$ for $`n\ge1`$.
- The rule must cover every input that isn't a base case, and must use only values that are themselves defined.

**3. Termination: a decreasing measure.** Every chain of recursive calls must reach a base case. The standard way to guarantee this is a *measure*, a function $`\mu`$ from inputs to a well-founded set such as $`\mathbb{N}`$, that strictly decreases with each call.
- Factorial: $`\mu(n)=n`$.
- Euclid's algorithm: $`\mu(a,b)=b`$, since $`a\bmod b< b`$.
- Ackermann: the pair $`(m,n)`$ decreases in lexicographic order, which is well-founded even though $`n`$ can increase.

**Additional conditions**
- **Well-definedness of the step:** the recursive call must stay in the function's domain (no calls on negative numbers for factorial).
- **Uniqueness:** the equations should determine one function. For well-founded recursion, this is guaranteed by the recursion theorem.

**A cautionary example.** The Collatz function
```math
c(n)=\begin{cases}1& n=1,\\ c(n/2)& n\text{ even},\\ c(3n+1)&n\text{ odd},\ n>1,\end{cases}
```
has a base case and a recursive step, but no known decreasing measure, because $`3n+1`$ is bigger than $`n`$. Whether it terminates for every $`n`$ is the famous open Collatz problem.

In proof assistants like Lean, termination must be proved: Lean accepts structural recursion automatically and asks for a decreasing measure (`termination_by`) in other cases.


## Prompt 11

**Zvi:** How does recursion help us finitely define infinite processes?

(Give examples from number theory, sequences, and programming.)

**Claude:**

Recursion lets a finite description specify infinitely many values, or an infinite process, by describing a single step and a starting point.

**Number theory**
- The natural numbers themselves: $`0`$, and the successor of any number. Two clauses generate an infinite set.
- Addition and multiplication by recursion: $`a+0=a`$, $`a+S(b)=S(a+b)`$. Finitely many equations define $`a+b`$ for all infinitely many pairs.
- Euclid's algorithm: one rule handles every pair of numbers.

**Sequences**
- Fibonacci numbers: one equation and two initial values define an infinite sequence.
- Newton's method: $`x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}`$ defines an infinite sequence that converges to a root. The infinite process is "the limit of the recursion".
- Continued fractions: $`\sqrt2=1+\cfrac{1}{2+\cfrac{1}{2+\cdots}}`$, defined by the recursion $`x=1+\frac{1}{1+x}`$.

**Geometry and fractals**
- The Koch snowflake or the Sierpiński triangle: a finite rule ("replace each segment by four smaller ones") applied recursively defines an infinitely detailed shape.

**Programming**
- A recursive function definition is finite code that handles inputs of any size:
```python
def length(lst):
    return 0 if not lst else 1 + length(lst[1:])
```
- Infinite data structures in lazy languages, such as Haskell's `fibs = 0 : 1 : zipWith (+) fibs (tail fibs)`, are finite definitions of infinite sequences, computed only as far as needed.
- Grammars: a finite set of recursive rules generates infinitely many programs or sentences.

**The underlying idea.** Recursion replaces an infinite object by a finite *rule for continuing*. This is how mathematics handles infinity constructively: we never write down infinitely many things, we write down how to produce the next one. Induction then lets us prove properties of all of them, again with finitely many steps.
