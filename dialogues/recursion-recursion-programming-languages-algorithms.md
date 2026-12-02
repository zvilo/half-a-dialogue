# Recursion, Programming Languages, and Algorithms

*Recursion and Induction — Recursion, Programming Languages, and Algorithms*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** How is recursion implemented in functional programming languages like Lisp or Haskell?

(Show code examples and relate them to the $`\lambda`$-calculus.)

**Claude:**

In functional languages, recursion is the primary way to repeat a computation: there are no loops in the imperative sense, and functions are defined in terms of themselves.

**Lisp**
```lisp
(defun factorial (n)
  (if (= n 0)
      1
      (* n (factorial (- n 1)))))

(defun my-length (lst)
  (if (null lst)
      0
      (+ 1 (my-length (cdr lst)))))
```
McCarthy's 1960 paper "Recursive Functions of Symbolic Expressions and Their Computation by Machine" introduced Lisp exactly as a language for recursive functions on lists.

**Haskell**
```haskell
factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- structural recursion on lists via pattern matching
myLength :: [a] -> Int
myLength []     = 0
myLength (_:xs) = 1 + myLength xs

-- recursion schemes: foldr captures the common pattern
mySum :: [Integer] -> Integer
mySum = foldr (+) 0
```

**How recursion works underneath.** In a typical implementation, each call pushes a frame on a call stack; the base case returns, and frames are popped as results combine. Functional compilers optimize tail calls into jumps, so tail-recursive functions run in constant stack space.

**Relation to the $`\lambda`$-calculus.** In the pure $`\lambda`$-calculus, functions are anonymous, so a function can't refer to itself by name. Recursion is obtained through a **fixed-point combinator**, such as Curry's
```math
Y=\lambda f.\,(\lambda x.\,f\,(x\,x))\,(\lambda x.\,f\,(x\,x)),
```
which satisfies $`Y\,F=F\,(Y\,F)`$. To define factorial, write the non-recursive "step"
```math
F=\lambda f.\,\lambda n.\ \mathtt{if}\ n=0\ \mathtt{then}\ 1\ \mathtt{else}\ n\cdot f(n-1),
```
and set $`\mathtt{fact}=Y\,F`$. Then $`\mathtt{fact}`$ is a fixed point of $`F`$: it's the function that, when plugged into the step, gives itself back. In Haskell, the same idea is the library function `fix`:
```haskell
import Data.Function (fix)
factorial = fix (\f n -> if n == 0 then 1 else n * f (n - 1))
```
So named recursion in Lisp and Haskell is syntactic convenience over the fixed-point construction of the $`\lambda`$-calculus (in typed languages, `fix` or recursive definitions are built in, since $`Y`$ itself doesn't type-check in simply typed $`\lambda`$-calculus).


## Prompt 2

**Zvi:** What is the role of recursion in compiler design and syntax analysis?

(Use BNF and parse trees to illustrate recursive grammars.)

**Claude:**

Recursion appears at the heart of compilers in two places: the grammars that define programming languages are recursive, and the parsers that read programs are naturally recursive.

**Recursive grammars in BNF.** Arithmetic expressions:
```
<expr>   ::= <expr> "+" <term>   | <term>
<term>   ::= <term> "*" <factor> | <factor>
<factor> ::= NUMBER | "(" <expr> ")"
```
The recursion is visible: `<expr>` is defined in terms of `<expr>`, and `<factor>` contains `<expr>` inside parentheses. A finite grammar defines infinitely many expressions, such as `2*(3+(4*5))`, nested to any depth.

**Parse trees.** The expression `2 * (3 + 4)` has the tree
```
        expr
         |
        term
      /  |   \
   term  *  factor
    |        / | \
  factor   (  expr  )
    |        / | \
    2     expr + term
            |      |
           term  factor
            |      |
          factor   4
            |
            3
```
Each subtree is itself a parse tree for a sub-expression: the tree is a recursive data structure.

**Recursive-descent parsing.** Each nonterminal becomes a function that calls the functions for the nonterminals in its rules. Left recursion (`<expr> ::= <expr> + <term>`) would make the function call itself forever, so it's rewritten as iteration:
```python
def expr():                 # expr ::= term ("+" term)*
    v = term()
    while peek() == '+':
        next_token(); v += term()
    return v

def term():                 # term ::= factor ("*" factor)*
    v = factor()
    while peek() == '*':
        next_token(); v *= factor()
    return v

def factor():               # factor ::= NUMBER | "(" expr ")"
    if peek() == '(':
        next_token(); v = expr(); expect(')'); return v
    return number()
```
Here `factor` calls `expr`, which calls `term`, which calls `factor`: mutual recursion that mirrors the grammar exactly.

**Beyond parsing.** Later compiler stages are recursive traversals of the syntax tree: type checking (the type of `e1 + e2` depends on the types of `e1` and `e2`), code generation, and optimization. The whole pipeline is structural recursion on trees, which is why compilers are often written in functional languages.


## Prompt 3

**Zvi:** How can recursive algorithms be optimized or transformed into iterative ones?

(Introduce tail recursion and recursion-to-iteration techniques.)

**Claude:**

Recursion can be turned into iteration in several standard ways, from the simplest special case to the general method.

**1. Tail recursion.** A call is in *tail position* if its result is returned directly, with nothing left to do afterwards. A tail-recursive function can be compiled into a loop, because the current stack frame is no longer needed.

Not tail-recursive (the multiplication happens after the call returns):
```python
def fact(n):
    return 1 if n == 0 else n * fact(n - 1)
```
Tail-recursive, using an **accumulator**:
```python
def fact_acc(n, acc=1):
    return acc if n == 0 else fact_acc(n - 1, acc * n)
```
which a compiler with tail-call optimization turns into
```python
def fact_iter(n):
    acc = 1
    while n > 0:
        acc, n = acc * n, n - 1
    return acc
```
(Python itself doesn't optimize tail calls; Scheme guarantees it, and many functional languages do it.)

**2. Memoization and dynamic programming.** For recursions with overlapping subproblems, such as Fibonacci, store results. Bottom-up dynamic programming computes from the base cases upward:
```python
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```
This turns exponential time into linear time and recursion into a loop.

**3. Explicit stack.** Any recursion can be simulated by managing a stack yourself. Depth-first traversal of a tree:
```python
def dfs(root):
    stack = [root]
    while stack:
        node = stack.pop()
        visit(node)
        stack.extend(reversed(node.children))
```
This avoids stack-overflow limits and gives control over memory.

**4. Continuation-passing style (CPS).** Rewrite the function so that every call is a tail call, by passing "what to do next" as an argument (a continuation). After CPS conversion, all calls are tail calls; the continuations play the role of the stack. Compilers use this as an intermediate representation.

**5. Closed forms.** Sometimes the recursion can be solved: Fibonacci by Binet's formula, linear recurrences by characteristic equations. Then no iteration is needed at all, though numerical precision becomes a concern.

**Trade-offs.** Recursive code is often clearer and closer to the mathematical definition; iterative code avoids stack overhead and limits. A good practice is to write the recursive version first, prove it correct, and then transform it mechanically, so that correctness carries over.


## Prompt 4

**Zvi:** How does recursion appear in algorithms like quicksort, mergesort, and backtracking?

(Discuss algorithm design and complexity.)

**Claude:**

These algorithms all follow the **divide-and-conquer** or **search-tree** patterns, where recursion is the natural design tool and also the key to analysis.

**Mergesort.** Split the list in half, sort each half recursively, merge the results.
```python
def mergesort(a):
    if len(a) <= 1: return a
    m = len(a) // 2
    return merge(mergesort(a[:m]), mergesort(a[m:]))
```
Its running time satisfies $`T(n)=2T(n/2)+\Theta(n)`$, so $`T(n)=\Theta(n\log n)`$ by the master theorem. It's stable and has guaranteed worst-case performance, at the cost of $`\Theta(n)`$ extra space.

**Quicksort.** Choose a pivot, partition into smaller and larger elements, sort each part recursively.
```python
def quicksort(a):
    if len(a) <= 1: return a
    p = a[len(a) // 2]
    return (quicksort([x for x in a if x < p]) + [x for x in a if x == p]
            + quicksort([x for x in a if x > p]))
```
With balanced partitions, $`T(n)=2T(n/2)+\Theta(n)=\Theta(n\log n)`$; in the worst case (always the smallest or largest pivot), $`T(n)=T(n-1)+\Theta(n)=\Theta(n^2)`$. With a random pivot, the expected time is $`\Theta(n\log n)`$. In practice it's usually the fastest comparison sort, working in place.

**Backtracking.** Build a solution step by step, recursing on each choice and undoing it when it leads to a dead end. The eight queens problem:
```python
def queens(n, row=0, cols=(), d1=(), d2=()):
    if row == n: return 1
    count = 0
    for c in range(n):
        if c not in cols and row - c not in d1 and row + c not in d2:
            count += queens(n, row + 1, cols + (c,), d1 + (row - c,), d2 + (row + c,))
    return count
# queens(8) == 92
```
The recursion explores a search tree; pruning (rejecting invalid partial solutions early) is what makes it feasible. Worst-case time is exponential, but pruning reduces the explored tree enormously.

**Design lessons**
- *Divide and conquer:* the recursion is in the problem's structure; analysis uses recurrences.
- *Backtracking:* the recursion is in the search; analysis bounds the size of the search tree.
- In both, correctness proofs are inductions that mirror the recursion: if the recursive calls are correct for smaller inputs, the combination is correct.


## Prompt 5

**Zvi:** Construct an algebraic formula for the Fibonacci numbers.

**Claude:**

The Fibonacci numbers, $`F_0=0`$, $`F_1=1`$, $`F_{n}=F_{n-1}+F_{n-2}`$, have the closed form (Binet's formula)
```math
F_n=\frac{\varphi^n-\psi^n}{\sqrt5},\qquad \varphi=\frac{1+\sqrt5}{2},\quad \psi=\frac{1-\sqrt5}{2}.
```

**Derivation.** Try solutions of the form $`F_n=r^n`$. Substituting into the recurrence gives $`r^2=r+1`$, the characteristic equation, with roots $`\varphi`$ and $`\psi`$. The general solution of the recurrence is $`F_n=A\varphi^n+B\psi^n`$. The initial conditions give
```math
A+B=0,\qquad A\varphi+B\psi=1,
```
so $`A=\frac{1}{\varphi-\psi}=\frac{1}{\sqrt5}`$ and $`B=-\frac1{\sqrt5}`$.

**Check:** $`F_2=\frac{\varphi^2-\psi^2}{\sqrt5}=\frac{(\varphi-\psi)(\varphi+\psi)}{\sqrt5}=\frac{\sqrt5\cdot1}{\sqrt5}=1`$. ✓

**Consequences**
- Since $`|\psi|<1`$, $`\psi^n\to0`$, so $`F_n`$ is the integer nearest to $`\frac{\varphi^n}{\sqrt5}`$.
- $`\frac{F_{n+1}}{F_n}\to\varphi\approx1.618`$, the golden ratio.

**Matrix form.**
```math
\begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}=\begin{pmatrix}1&1\\1&0\end{pmatrix}^n,
```
and the eigenvalues of the matrix are $`\varphi`$ and $`\psi`$, which is another route to Binet's formula. The matrix form also gives an $`O(\log n)`$ algorithm by repeated squaring, which uses exact integer arithmetic and avoids the precision problems of computing with $`\sqrt5`$.

![Left: a binary tree of calls F5, F4, F3 and so on. Right: exponential growth of naive calls versus a straight line for the memoised version.](fig/recursion-recursion-programming-languages-algorithms-p05-1.svg)

*Figure 1. Left: the call tree of the naive recursive Fibonacci function repeats the same subproblems (orange leaves are base cases). Right: its number of calls grows like φⁿ, while memoisation, iteration or the closed formula (Binet) need only about n steps.*


## Prompt 6

**Zvi:** Generate an algorithm that receives a recursive formula and outputs an algebraic formula for that recursive formula.

**Claude:**

For **linear recurrences with constant coefficients**, there's a complete algorithm. For general recurrences, no algorithm can exist, so the scope matters. Here's the algorithm for the linear case:

**Input:** a recurrence $`a_n=c_1a_{n-1}+c_2a_{n-2}+\cdots+c_ka_{n-k}`$ and initial values $`a_0,\dots,a_{k-1}`$.

**Algorithm**
1. Form the characteristic polynomial $`p(r)=r^k-c_1r^{k-1}-\cdots-c_k`$.
2. Find its roots $`r_1,\dots,r_s`$ with multiplicities $`m_1,\dots,m_s`$.
3. The general solution is $`a_n=\sum_{j=1}^{s}P_j(n)\,r_j^n`$, where $`P_j`$ is a polynomial of degree less than $`m_j`$ with unknown coefficients.
4. Solve the linear system given by the $`k`$ initial values for the unknown coefficients.
5. Output the formula.

**Python with SymPy**
```python
import sympy as sp

def closed_form(coeffs, initial):
    """coeffs = [c1, ..., ck] for a_n = c1 a_{n-1} + ... + ck a_{n-k};
       initial = [a_0, ..., a_{k-1}]"""
    n, r = sp.symbols('n r')
    k = len(coeffs)
    p = r**k - sum(c * r**(k - 1 - i) for i, c in enumerate(coeffs))
    roots = sp.roots(sp.Poly(p, r))          # {root: multiplicity}
    unknowns, terms = [], []
    for root, mult in roots.items():
        for j in range(mult):
            u = sp.Symbol(f'u{len(unknowns)}')
            unknowns.append(u)
            terms.append(u * n**j * root**n)
    general = sum(terms)
    eqs = [sp.Eq(general.subs(n, i), initial[i]) for i in range(k)]
    sol = sp.solve(eqs, unknowns, dict=True)[0]
    return sp.simplify(general.subs(sol))

print(closed_form([1, 1], [0, 1]))      # Binet's formula for Fibonacci
print(closed_form([2, -1], [0, 1]))     # a_n = 2a_{n-1} - a_{n-2}: gives n
```
SymPy also has `rsolve`, which does this and handles some non-homogeneous terms.

**Extensions**
- *Non-homogeneous terms* (polynomial or exponential right-hand sides): add a particular solution, found by undetermined coefficients or generating functions.
- *Recurrences with polynomial coefficients* (holonomic sequences): there are algorithms (Petkovšek's Hyper, 1992) that find all closed-form solutions of hypergeometric type, if they exist.

**Limits.** For nonlinear recurrences there's no general algorithm, and often no closed form at all. The logistic map $`x_{n+1}=rx_n(1-x_n)`$ has closed forms only for special values of $`r`$ (for example $`r=4`$), and in general shows chaos. The Collatz recursion is a simple nonlinear recursion whose long-term behavior is unknown. And by a Turing-machine encoding, determining whether a general recursive definition even terminates is undecidable.


## Prompt 7

**Zvi:** Can you create a narrative or classroom module tracing recursion from Euclid to AI?

(Integrate mathematics, computer science, linguistics, and philosophy.)

**Claude:**

Here's a classroom module in six sessions, each with a central question, an activity and a connection to the next.

**Session 1: Euclid and the oldest algorithm (mathematics)**
- *Question:* How can a problem be solved by reducing it to a smaller version of itself?
- *Activity:* Students run Euclid's algorithm by hand, then with rods of two lengths (anthyphairesis, repeated subtraction). They explain why it stops.
- *Concepts:* base case, reduction step, termination.

**Session 2: Rabbits, triangles and induction (mathematics)**
- *Question:* How can a finite rule describe an infinite sequence, and how can we prove facts about all of it?
- *Activity:* Fibonacci's rabbits and Pascal's triangle. Students conjecture patterns (sums of rows, every third Fibonacci number is even) and prove one by induction.
- *Concepts:* recursive definitions and inductive proofs as mirror images.

**Session 3: Pāṇini and Chomsky (linguistics)**
- *Question:* How can a finite grammar generate infinitely many sentences?
- *Activity:* Students write a small recursive grammar for noun phrases ("the cat that chased the rat that ate the cheese…") and generate sentences. They compare with a BNF grammar for arithmetic.
- *Concepts:* generative grammar, self-embedding, parse trees.

**Session 4: Gödel, Church and Turing (logic)**
- *Question:* What does "computable" mean?
- *Activity:* Students define functions by primitive recursion, meet the Ackermann function, and simulate a small Turing machine. A discussion of the halting problem by a diagonal argument.
- *Concepts:* primitive versus general recursion, undecidability, self-reference.

**Session 5: Recursion in programs (computer science)**
- *Question:* How do computers execute recursion, and when should we avoid it?
- *Activity:* Students write recursive and iterative Fibonacci, time them, and add memoization. They implement mergesort and backtracking for eight queens.
- *Concepts:* call stack, dynamic programming, divide and conquer, tail recursion.

**Session 6: Recursion, AI and the mind (philosophy)**
- *Question:* Is recursion what makes human thought special, and do LLMs have it?
- *Activity:* Students test an LLM on deeply nested sentences and recursive puzzles, and examine where it fails. They discuss Hofstadter's "strange loops" and self-reference.
- *Concepts:* recursion as a property of thought, self-models, the limits of pattern-based systems.

**Assessment.** A final project in which students choose one recursive structure (a fractal, a grammar, an algorithm, a proof) and present its history, a formal definition, an implementation and a philosophical reflection, including a dialogue with an LLM in which they caught at least one error.


## Prompt 8

**Zvi:** What is the cultural or philosophical significance of recursion in human thought?

(Reflect on recursion in art, cognition, self-reference, and paradoxes.)

**Claude:**

Recursion has a significance far beyond mathematics, because it's one of the few ways a finite mind can grasp the infinite, and because it allows self-reference, which is both creative and paradoxical.

**Cognition.** Humans think recursively when we embed thoughts in thoughts: "she knows that I think that he believes…" (theory of mind), plan hierarchically (goals within goals), and understand nested sentences. Whether recursion is uniquely human is debated: Hauser, Chomsky and Fitch proposed it as the core of the language faculty, while others find recursion-like abilities in animal cognition or deny that all languages use it.

**Self-reference and paradox.** The liar sentence ("this sentence is false") is recursion that loops without a base case. Gödel turned this into a theorem: a sentence that says "I am not provable" can be constructed in arithmetic, so arithmetic is incomplete. Turing's halting problem uses the same diagonal self-reference. Russell's paradox (the set of all sets that don't contain themselves) forced the reconstruction of set theory. Recursion without a well-founded base produces paradox; with one, it produces definitions.

**Art.**
- *Visual art:* M. C. Escher's *Drawing Hands* (two hands drawing each other), *Print Gallery*, and his tessellations; the Droste effect, an image containing itself.
- *Literature:* stories within stories: *One Thousand and One Nights*, Borges's "The Garden of Forking Paths" and "The Library of Babel", Calvino's *If on a Winter's Night a Traveler*.
- *Music:* canons and fugues, where a theme is imitated by itself at different times and scales (Bach's *Musical Offering*, with its "endlessly rising canon").

**Philosophy.** Self-reflection, a mind thinking about itself, is recursive, and so is self-consciousness in many philosophical accounts. Hofstadter's *Gödel, Escher, Bach* (1979) argued that "strange loops", levels of a system that refer back to themselves, are the essence of the self.

**For learning.** Recursion is also a learning strategy: we understand a complex idea by understanding its parts, which are understood through their parts, down to a base of things we already know. When there's no base, we get circular definitions, which is exactly the problem students face when they skip definitions.


## Prompt 9

**Zvi:** How do recursive structures appear in natural and social phenomena?

(Give examples from biology (e.g., fractals), history, or networks.)

**Claude:**

Recursive structures appear wherever a process repeats at different scales or builds on its own output.

**Biology**
- *Branching:* trees, rivers of blood vessels, bronchial trees in the lungs, neurons' dendrites. Each branch splits into smaller branches with similar structure, giving fractal-like geometry over several scales. Lindenmayer's L-systems (1968) model plant growth with recursive rewriting rules.
- *Ferns and Romanesco broccoli:* each part resembles the whole, for several levels.
- *Development:* cell division is recursive (each cell produces cells that divide), and genetic regulatory networks re-use the same modules at different stages.
- *Population growth:* the Fibonacci rabbits are an idealized recursion; real population models such as the logistic map are recursive and can become chaotic.

**Physics and geography**
- Coastlines and mountains have statistically self-similar shapes, which Mandelbrot studied in "How Long Is the Coast of Britain?" (1967).
- Turbulence: Richardson's description of eddies breaking into smaller eddies ("big whirls have little whirls…"), formalized in Kolmogorov's 1941 theory.

**Social phenomena**
- *Organizations:* hierarchies of units within units: armies, corporations, governments.
- *History:* recursive narratives (history of the history of an idea), and events whose causes are themselves effects of earlier patterns. Historians debate cyclical models of history, which are recursive in a loose sense.
- *Language and law:* laws that refer to other laws, and legal interpretation that builds on precedent.

**Networks**
- *The web and citation networks:* PageRank defines importance recursively: a page is important if important pages link to it. It's a fixed-point equation solved by iteration.
- *Scale-free networks:* preferential attachment, where new nodes link to well-connected nodes, is a recursive growth process.
- *Hierarchical modularity:* modules within modules in biological and social networks.

**A caution.** Natural fractals are self-similar only over a limited range of scales, from a smallest to a largest size; mathematical recursion continues forever. Recognizing where a recursive description stops being accurate is part of modeling well.
