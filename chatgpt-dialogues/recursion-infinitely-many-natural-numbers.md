# Infinitely Many Natural Numbers

*Recursion and Induction — Infinitely Many Natural Numbers*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Do you know what the Peano axioms are?

**ChatGPT:**

Choose zero and successor. Zero is not a successor, successor is injective, and induction says that a property containing zero and closed under successor holds for every natural number. In first-order arithmetic induction is an axiom schema.

## Prompt 2

**Zvi:** Combining the Peano axioms with Cantor's definition of cardinality allows us to define when a set has $i$ elements. Can you explain why Cantor plus Peano is an infinite scheme of metaphors?

**ChatGPT:**

A set has $n$ elements when it is bijective with the first $n$ naturals. If the natural numbers formed a finite set, the injective successor would be surjective on it, contradicting the absence of a predecessor for zero. In a set-theoretic construction one also states the axiom providing an infinite set.

## Prompt 3

**Zvi:** Let's imagine a civilization that uses graph theory instead of the natural numbers as the basic building block of its mathematics. Can you find a sequence of metaphors equivalent to the Cantor–Peano infinite sequence of metaphors that forms the building blocks of human mathematics?

**ChatGPT:**

Use the empty path as zero, extending a path by one vertex as successor, and concatenation without identifying vertices as addition. To model cardinality abstractly, identify objects when their vertex sets admit a bijection.

## Prompt 4

**Zvi:** What do you think about replacing Peano's system with a system of paths, where the number $i$ is replaced by the path that contains $i$ nodes, and the successor operation is replaced by adding a vertex connected to one of the path's endpoints (for example, on the right)? Cantor's definition of cardinality is replaced with a function from a connected graph to a path with the same number of nodes. The function needs to be surjective and a graph homomorphism.

**ChatGPT:**

It works if the numeral is the isomorphism class of a path with $i$ vertices. Fix an endpoint for the extension or use rooted paths. Every nonempty finite path in this construction is obtained from a unique smaller numeral up to isomorphism.

## Prompt 5

**Zvi:** I think there is a problem: according to our scheme, disconnected graphs with $n$ nodes do not have cardinality $n$.

**ChatGPT:**

Only the representatives of numerals need be paths. Define the size of an arbitrary graph by a bijection from its vertex set to the vertex set of a numeral path. A graph with $n$ isolated vertices then has size $n$ while its connectivity and edge count differ from the representative.

## Prompt 6

**Zvi:** Can you explain what Lean 4 is?

**ChatGPT:**

Lean 4 is a programming language and interactive theorem prover. A theorem is represented by a type and a proof by a term of that type. Tactics help construct the term, and the kernel checks it.

## Prompt 7

**Zvi:** I'd like you to write the proof that there are infinitely many natural numbers in Lean 4. The basic idea of the proof is to use the induction mechanism built into Lean 4. The theorem we wish to prove is:
beginlstlisting
import Mathlib 
 theorem naturals_infinite'  : ∀ n : ℕ, ∃ m : ℕ, m > n := by
sorry
endlstlisting
Ask the LLM to replace the  sorry  with a real proof.

**ChatGPT:**

One inductive formulation proves a strictly larger natural for every input. This directly excludes a largest element. The shorter proof chooses $n+1$ immediately. 
~~~lean
import Mathlib
theorem larger_nat (n : ℕ) : ∃ m : ℕ, n < m := by
  induction n with
  | zero => exact ⟨1, by decide⟩
  | succ n ih =>
    obtain ⟨m, hm⟩ := ih
    exact ⟨m+1, Nat.succ_lt_succ hm⟩
~~~

## Prompt 8

**Zvi:** I'd like to test your proof in the online Lean 4 editor. Can you provide the link?

**ChatGPT:**

Use the [Lean 4 web editor](https://live.lean-lang.org/). Select a project with Mathlib available for examples beginning with its import. The proof above is supplied as source rather than a reported compilation result.

## Prompt 9

**Zvi:** Can you now change the proof so that it works for the theorem
beginlstlisting
import Mathlib 
 theorem primes_infinite'  :
∀ n : ℕ, ∃ p : ℕ, Nat.Prime p ∧ p > n := by
sorry
endlstlisting

**ChatGPT:**

Apply Mathlib's theorem giving a prime at least as large as any prescribed natural, with bound $n+1$. The following is a proposed Lean 4 proof. 
~~~lean
import Mathlib
theorem primes_infinite' : ∀ n : ℕ, ∃ p : ℕ, Nat.Prime p ∧ p > n := by
  intro n
  obtain ⟨p, h, hp⟩ := Nat.exists_infinite_primes (n + 1)
  exact ⟨p, hp, by omega⟩
~~~

[Dialogue index](README.md)
