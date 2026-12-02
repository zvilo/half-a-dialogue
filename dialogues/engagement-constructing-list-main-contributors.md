# Constructing the List of Main Contributors

*Engagement — Example: Generating a Historical List*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I am interested in the main people who contributed to the concept of graph algorithms. Can you provide a list of such people?

**Claude:**

Here's a list of people who shaped graph algorithms, roughly in chronological order.

**Foundations of graph theory**
- **Leonhard Euler** (1736): the Königsberg bridges problem, the first theorem of graph theory, and the criterion for Eulerian paths.
- **Gustav Kirchhoff** (1847): spanning trees in electrical networks, and the matrix-tree theorem.
- **Arthur Cayley** (1857, 1889): enumeration of trees; Cayley's formula $`n^{n-2}`$ for labeled trees.
- **William Rowan Hamilton** (1857): the Icosian game and Hamiltonian cycles.
- **Dénes Kőnig** (1931, 1936): the first textbook of graph theory; Kőnig's theorem on bipartite matchings.
- **Philip Hall** (1935): the marriage theorem.

**Classical algorithms (1950s–1960s)**
- **Joseph Kruskal** (1956) and **Robert Prim** (1957): minimum spanning trees.
- **Edsger Dijkstra** (1959): shortest paths with non-negative weights.
- **Richard Bellman** (1958) and **Lester Ford**: shortest paths with negative weights; dynamic programming.
- **L. R. Ford Jr. and D. R. Fulkerson** (1956): maximum flow and the max-flow min-cut theorem.
- **Harold Kuhn** (1955): the Hungarian method for assignment.
- **Edward F. Moore** (1959) and **C. Y. Lee** (1961): breadth-first search for mazes and routing.
- **Robert Floyd and Stephen Warshall** (1962): all-pairs shortest paths and transitive closure.
- **Jack Edmonds** (1965): maximum matching in general graphs ("Paths, Trees, and Flowers"), and the idea that polynomial time is the mark of a good algorithm.

**Structure and complexity (1970s onward)**
- **John Hopcroft and Robert Tarjan** (1970s): depth-first search techniques, linear-time planarity testing, strongly connected components.
- **Stephen Cook** (1971) and **Richard Karp** (1972): NP-completeness, including many graph problems (Hamiltonian cycle, clique, vertex cover).
- **Nicos Christofides** (1976): an approximation algorithm for the traveling salesman problem.
- **László Lovász**: matchings, perfect graphs, the theta function, and much more.
- **Neil Robertson and Paul Seymour**: the graph minor theory, with deep algorithmic consequences.

**Recent landmarks**
- **David Karger** (1993): randomized minimum cut.
- **Daniel Spielman and Shang-Hua Teng** (2004): nearly linear-time Laplacian solvers.
- **Li Chen, Rasmus Kyng, Yang P. Liu, Richard Peng, Maximilian Probst Gutenberg and Sushant Sachdeva** (2022): almost-linear-time maximum flow.

It's a long and necessarily incomplete list. If you're interested in a particular area (flows, matchings, shortest paths), I can go deeper.


## Prompt 2

**Zvi:** I think you have forgotten some really key people.

**Claude:**

You may well be right; any list like this has gaps. Let me add several people who are often under-represented in such lists:

- **Otakar Borůvka** (1926): the first algorithm for the minimum spanning tree, developed for the electrical network of Moravia. It predates Kruskal and Prim by three decades.
- **Vojtěch Jarník** (1930): the algorithm later rediscovered by Prim (and by Dijkstra), sometimes called the Jarník–Prim algorithm.
- **Jenő Egerváry** (1931): the combinatorial result on which Kuhn based the Hungarian method, which Kuhn named in honor of Kőnig and Egerváry.
- **Charles Pierre Trémaux** (19th century) and **Gaston Tarry** (1895): maze-solving procedures that are essentially depth-first search.
- **Gustave Monge** (1781): the transportation problem, a precursor of flow and assignment problems.
- **T. E. Harris and F. S. Ross** (1955): the Soviet rail network study that motivated the max-flow min-cut problem.
- **A. N. Tolstoi** (1930): early work on transportation problems on networks in the Soviet Union.
- **Leonid Kantorovich** (1939): linear programming and transportation.
- **Claude Berge**: matching theory (Berge's augmenting path theorem, 1957) and perfect graphs.
- **W. T. Tutte**: matching theory and much of modern structural graph theory.
- **Paul Erdős**: random graphs and extremal graph theory, foundations for probabilistic algorithms.

Which people did you have in mind? I'd like to make sure the list covers them.


## Prompt 3

**Zvi:** What about Borruvka? Do you prefer scientists from the West to scientists from the East? Are you prejudiced? What about minorities?

**Claude:**

That's a fair challenge, and Borůvka is a clear example of the problem: his 1926 algorithm for minimum spanning trees is the first in the field, and it was not in my first list.

**Is there a bias?** I don't hold preferences in the human sense, but my answers reflect the sources I was trained on, and those sources have well-documented biases:
- **Language.** Borůvka and Jarník published in Czech; Kantorovich and Tolstoi in Russian; Egerváry in Hungarian. English-language textbooks often cite only later English-language rediscoveries (Kruskal, Prim), so those names dominate.
- **Textbook canon.** Standard algorithms textbooks name algorithms after the people who popularized them in the West, which shapes what's repeated.
- **Cold War separation.** Soviet and Eastern European work was often less accessible to Western researchers.
- **Gender and minorities.** Contributions of women and minority researchers have historically been under-credited. Examples in nearby areas: Rózsa Péter in recursion theory; Edith Clarke in power-network analysis; in modern graph algorithms, Éva Tardos (network flows), Maria Chudnovsky (one of the four authors of the proof of the strong perfect graph theorem) and Virginia Vassilevska Williams (fine-grained complexity, matrix multiplication).

So the honest answer is: yes, the first list shows the bias of the dominant English-language canon, and it's a good example of why lists from an LLM should be checked against primary sources and against histories written from other perspectives. A useful follow-up prompt is "Who did this first, and in what language did they publish?"

Graham and Hell's article "On the History of the Minimum Spanning Tree Problem" (1985) is a good source for the early, non-Western history of MSTs.

![Vertical timeline of 19 entries from 1736 to 2022, three of them highlighted in orange.](fig/engagement-constructing-list-main-contributors-p03-1.svg)

*Figure 1. The contributors named in the dialogue, in order. The first list omitted Borůvka, Jarník and Egerváry, whose early work on spanning trees and matchings was added (orange) only after the user asked why scientists from the East were missing: a small case study in checking an LLM's lists.*


## Prompt 4

**Zvi:** Did you forget Ada and Borruvka?

**Claude:**

I've now included Borůvka. On Ada Lovelace, I'd draw a distinction.

**Borůvka.** Yes, he belongs on any list of graph-algorithm pioneers: his 1926 papers ("O jistém problému minimálním" and a companion paper) gave the first minimum spanning tree algorithm. His method, in which each component simultaneously picks its cheapest outgoing edge, is still used, especially in parallel and distributed computing, because it naturally works in rounds.

**Ada Lovelace.** Lovelace (1815–1852) is rightly honored for her 1843 notes on Babbage's Analytical Engine, which include what is often called the first published computer program, a procedure for computing Bernoulli numbers, and a remarkable discussion of what computing machines might do beyond calculation. She belongs on a list of pioneers of *algorithms and programming* in general.

But she didn't work on *graph* algorithms, so including her in a list specific to graph algorithms would stretch the category. If the list is broadened to "people who shaped the concept of the algorithm", she should definitely be there, alongside al-Khwārizmī, Babbage, Turing and others.

So: Borůvka belongs, and was missing. Lovelace belongs in a broader list of algorithm pioneers rather than this one, and I'm happy to build that list too.


## Prompt 5

**Zvi:** Who defined the concept of the algorithm?

**Claude:**

No single person defined it; the concept developed over a long time and was made precise in the 1930s.

**The word.** "Algorithm" comes from the name of **Muḥammad ibn Mūsā al-Khwārizmī** (c. 780 – c. 850), a scholar in Baghdad whose book on Hindu–Arabic numerals was translated into Latin as *Algoritmi de numero Indorum*. "Algorism" first meant the procedures of decimal arithmetic.

**The informal concept.** Step-by-step procedures are far older: Babylonian methods for square roots, Euclid's algorithm, Chinese and Indian methods for solving equations. Leibniz dreamed of a calculus that would settle arguments by computation. In the nineteenth century, Babbage and Lovelace described procedures for a machine.

**The precise definition (1936).** The modern concept arose from Hilbert's *Entscheidungsproblem*, which asked for a mechanical method to decide mathematical statements. To prove that no such method exists, logicians had to define "mechanical method" precisely:
- **Alonzo Church**: λ-definable functions;
- **Alan Turing**: computable by a Turing machine, with an analysis of what a human computer does;
- **Emil Post**: a similar machine model;
- **Kurt Gödel, Jacques Herbrand and Stephen Kleene**: recursive functions.

These are equivalent, and the Church–Turing thesis identifies them with the intuitive notion of an algorithm. Turing's analysis is usually considered the most convincing argument that the formal definition captures the intuitive one.

**Later refinements.** **A. A. Markov** developed a theory of algorithms based on string rewriting (1951). **Donald Knuth**, in *The Art of Computer Programming* (1968), gave the widely quoted characterization: an algorithm has finiteness, definiteness, input, output and effectiveness. Yuri Gurevich's abstract state machines are a later attempt to define algorithms at any level of abstraction.

So if you need one name for the definition, Turing is the most common answer, with Church as co-discoverer; the name itself honors al-Khwārizmī.


## Prompt 6

**Zvi:** Can you explain your choice of the people in the list?

**Claude:**

The choices in my list followed a few criteria, which I should have stated:

1. **Foundational results:** people whose work created the field's basic objects or theorems (Euler, Kirchhoff, Cayley, Kőnig, Hall).
2. **Algorithms still taught today:** people whose algorithms appear in standard textbooks (Kruskal, Prim, Dijkstra, Bellman, Ford and Fulkerson, Floyd, Warshall, Edmonds, Hopcroft, Tarjan).
3. **Conceptual shifts:** people who changed how the field thinks (Edmonds on polynomial time, Cook and Karp on NP-completeness, Spielman and Teng on spectral methods).
4. **Recent milestones:** a few results that changed the state of the art (Karger, almost-linear max flow).

**Where those criteria went wrong.** Criterion 2, "taught today", imports the textbook canon's biases directly, which is why Borůvka and Jarník were missing: textbooks credit Kruskal and Prim. A better criterion would be **who did it first**, checked against historical sources, with later rediscoveries noted. That would have brought in Borůvka, Jarník, Egerváry, Tolstoi and Kantorovich.

**Other honest limitations**
- **Recency and fame:** I listed people whose names are attached to famous results, not people whose work was influential but less branded.
- **The list mixes graph theory and graph algorithms:** Euler and Cayley contributed to graph theory more than to algorithms in the modern sense.
- **Western and English-language sources dominate**, as discussed.

For a book chapter, I'd suggest building the list with explicit criteria and sources: for each person, the contribution, the year, the original publication and its language, and later rediscoveries. That turns the list from an LLM's opinion into a checkable historical claim.


## Prompt 7

**Zvi:** Can you provide me with the links to the list of key contributors to the concept of graph algorithms on the Web?

**Claude:**

I can't browse the web in this conversation, so I can't confirm that these pages are current, but these are stable, well-known resources that should exist:

- **Wikipedia, "Graph theory" (history section):** https://en.wikipedia.org/wiki/Graph_theory
- **Wikipedia, "List of algorithms" (graph algorithms section):** https://en.wikipedia.org/wiki/List_of_algorithms
- **Wikipedia, "Minimum spanning tree" (history, including Borůvka and Jarník):** https://en.wikipedia.org/wiki/Minimum_spanning_tree
- **MacTutor History of Mathematics archive** (biographies of Euler, Cayley, Kőnig, Borůvka and others): https://mathshistory.st-andrews.ac.uk/

For historical accounts written by specialists:
- R. L. Graham and P. Hell, "On the History of the Minimum Spanning Tree Problem", *Annals of the History of Computing* 7(1), 1985.
- A. Schrijver, "On the History of Combinatorial Optimization (till 1960)", in *Handbook of Discrete Optimization*, 2005; also available on Schrijver's homepage.
- N. Biggs, E. K. Lloyd and R. J. Wilson, *Graph Theory 1736–1936* (Oxford, 1976), with translations of original papers.

Please check the links before citing them, since URLs and page titles change.


## Prompt 8

**Zvi:** Is there a famous award for graph algorithms? If so, name it and provide the link to the web page of this award.

**Claude:**

There isn't a prize devoted solely to graph algorithms, but the closest and most famous is the **Fulkerson Prize**, named after D. R. Fulkerson (of the Ford–Fulkerson max-flow algorithm). It's awarded every three years, jointly by the Mathematical Optimization Society and the American Mathematical Society, for outstanding papers in discrete mathematics, and many winners are graph-algorithm results: for example, work on the strong perfect graph theorem, on graph minors, and on approximation algorithms.

Its page on the Mathematical Optimization Society's site: https://www.mathopt.org/?nav=fulkerson

Other prizes that often go to graph-algorithm work:
- **The Gödel Prize** (outstanding papers in theoretical computer science), whose winners include Spielman and Teng's nearly linear-time Laplacian solvers (2015).
- **The Knuth Prize** (lifetime contributions to the foundations of computer science), awarded to László Lovász among others.
- **The Turing Award**, which Dijkstra, Hopcroft, Tarjan, Karp and others received partly for graph algorithms.

As with the previous links, please verify the URLs before citing them.
