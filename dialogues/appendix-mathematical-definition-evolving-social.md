# Mathematical Definition of Evolving Social Networks

*Mathematical Background Using AI Prompts — Social Networks*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** **Basics of evolving networks:**

-  Define an evolving social network in the context of graph theory. How does it differ from a static network?

-  Discuss the significance of nodes ($`V_i`$) and edges ($`E_i`$) in the representation of a network at time $`t_i`$.

-  Explain the difference between discrete-time and continuous-time evolving networks. How might they be represented differently?

-  Describe a real-world scenario where capturing the evolution of a social network is crucial for understanding its dynamics.

**Claude:**

**An evolving social network** is a social network whose set of actors and set of relationships change over time. Mathematically, in the discrete version, it is a **sequence of graphs**
```math
\mathcal G=\big(G_1,G_2,\dots,G_T\big),\qquad G_i=(V_i,E_i),\quad E_i\subseteq V_i\times V_i,
```
observed at times $`t_1< t_2< \dots< t_T`$. A **static network** is a single graph $`G=(V,E)`$: a snapshot, or an aggregation of all interactions over a period into one graph.

**The differences:**
- A static network loses **order and timing**. If A talked to B on Monday and B talked to C on Tuesday, information could flow from A to C, but not from C to A. The aggregated static graph shows a symmetric path A–B–C and hides this.
- An evolving network allows questions about **change**: growth, densification, community formation and splitting, the rise and fall of central actors, and the timing of cascades.

**$`V_i`$ and $`E_i`$ at time $`t_i`$.**
- **$`V_i`$** is the set of actors **present** at time $`t_i`$. Nodes can enter (birth, joining, a character's first appearance in a play) and leave (death, quitting, exiting the story). Whether absent actors are kept as isolated nodes or removed is a modelling choice. It affects measures like density and average degree.
- **$`E_i`$** is the set of relationships **active** at $`t_i`$. These can be:
  - **state-like** ties that persist (friendship, marriage, employment), which are present over intervals;
  - **event-like** interactions that are instantaneous (a message, a meeting, a line of dialogue), which must be aggregated over a window around $`t_i`$ to form $`E_i`$.

  The **window size** is critical. Too small and the graph is nearly empty; too large and the timing is blurred.

Together, $`(V_i,E_i)`$ is a **snapshot**. The changes $`V_{i+1}\setminus V_i`$, $`V_i\setminus V_{i+1}`$, $`E_{i+1}\setminus E_i`$ and $`E_i\setminus E_{i+1}`$ are the **events** of the network's history: who joined, who left, which ties formed and which broke.

**Discrete-time versus continuous-time evolving networks.**

| | discrete time | continuous time |
|---|---|---|
| representation | sequence of snapshots $`G_1,\dots,G_T`$, or a 3-tensor $`A_{ij}^{(t)}`$ | a set of time-stamped **contacts** $`(i,j,t)`$ (or intervals $`(i,j,t_{\text{start}},t_{\text{end}})`$) |
| natural data | yearly surveys, census, scenes of a play, daily aggregates | email logs, phone calls, sensor contacts, chat messages |
| models | Markov chains on graphs, dynamic Erdős–Rényi, stochastic actor-oriented models | point processes (Poisson, Hawkes), continuous-time Markov chains |
| issues | choice of window and aggregation; simultaneity within a step | sparsity; need for time-respecting path definitions |

A continuous-time network can always be **discretised** into snapshots, losing resolution. A discrete-time network can be viewed as a continuous one observed at specific times.

**A real-world scenario: epidemic contact tracing.** During an epidemic, who infected whom depends on the **sequence** of contacts. A person who met an infected person *after* the latter recovered is not at risk. Static contact networks overestimate the possible paths of transmission. Time-respecting paths in the evolving network give the true set of possible infection chains. They show, for example, that hubs only matter while active, and that the timing of school terms or holidays changes outbreaks.

Other examples:
- tracking **communities in a company** during a merger (do the two groups integrate?);
- **financial networks** before a crisis (does interconnectedness grow?);
- **the network of characters in a drama**, scene by scene, where the evolution of the network *is* the plot.


## Prompt 2

**Zvi:** **Models for evolving networks:**

-  Introduce the concept of temporal networks. How do they emphasize timing and sequencing in network evolution?

-  Describe the dynamic Erdős–Rényi model. How does it use probabilistic methods to characterize network evolution?

-  Explain agent-based models in the context of evolving social networks. What are the advantages and limitations of such models?

**Claude:**

**Temporal networks** (Holme and Saramäki 2012) are evolving networks in which edges are **time-stamped contacts**, not permanent links. Their key concept is the **time-respecting path**: a sequence of contacts $`(v_0,v_1,t_1),(v_1,v_2,t_2),\dots`$ with $`t_1\le t_2\le\dots`$.

**Why timing and sequence matter.**
- **Reachability is not symmetric or transitive.** A can reach C through B only if the A–B contact comes *before* the B–C contact. So the set of nodes reachable from a node depends on the starting time.
- **Latency.** The fastest time-respecting path, the "temporal distance", can be very different from the static shortest path.
- **Burstiness.** Human activity comes in bursts (many messages, then long silences). The inter-event times are heavy-tailed, not exponential. Burstiness slows spreading processes compared with a Poisson process of the same average rate.
- **Temporal motifs and memory.** Sequences such as "A→B, then B→C within 10 minutes" (relay) occur more often than chance would predict.

**The dynamic Erdős–Rényi model.** The simplest probabilistic model of an evolving network (see, e.g., Zhang, Moore and Newman 2017). Each of the $`\binom n2`$ possible edges is an **independent two-state Markov chain**:
- if absent, it appears with probability $`a`$ per step (rate $`\alpha`$ in continuous time);
- if present, it disappears with probability $`b`$ per step (rate $`\beta`$).

**What it gives:**
- the **stationary density** is $`p=a/(a+b)`$, so each snapshot is an ordinary Erdős–Rényi graph $`G(n,p)`$;
- **edge persistence**: an edge's state is correlated with itself after $`\tau`$ steps by $`(1-a-b)^\tau`$;
- the **lifetime** of an edge is geometric with mean $`1/b`$, and the gap between its appearances has mean $`1/a`$.

A quick simulation confirms this ($`n=200`$, $`a=0.002`$, $`b=0.02`$):
```python
import numpy as np
rng = np.random.default_rng(0)
n, a, b, T = 200, 0.002, 0.02, 400
m = n * (n - 1) // 2
p = a / (a + b)
E = rng.random(m) < p                     # start in the stationary state
E0 = E.copy()
for t in range(1, T + 1):
    u = rng.random(m)
    E = np.where(E, u >= b, u < a)        # present edges survive w.p. 1-b; absent appear w.p. a
    if t in (1, 10, 50, 100):
        print(t, np.corrcoef(E0, E)[0, 1], (1 - a - b)**t)
```
```
stationary density a/(a+b) = 0.0909; simulated mean density = 0.0928
edge autocorrelation after   1 steps: simulated 0.977, theory 0.978
edge autocorrelation after  10 steps: simulated 0.804, theory 0.801
edge autocorrelation after  50 steps: simulated 0.343, theory 0.329
edge autocorrelation after 100 steps: simulated 0.100, theory 0.108
```
The model's strength is that everything can be calculated. Its weakness is that it has no structure: no triadic closure, no communities, no heterogeneity. Extensions include dynamic stochastic block models, activity-driven models (Perra et al. 2012), and models with preferential attachment and densification (Leskovec et al. 2005).

**Agent-based models (ABMs)** simulate individuals with rules of behaviour:
- whom to befriend, based on similarity, proximity or popularity;
- when to drop a tie;
- how to update opinions.

The network then emerges from many interacting agents. Examples are homophily-driven tie formation, opinion dynamics with bounded confidence, and Schelling-type segregation.

| advantages | limitations |
|---|---|
| can encode realistic, heterogeneous behaviour and decision rules | many parameters, often hard to calibrate or identify from data |
| reproduce emergent phenomena (segregation, cascades, polarisation) | results can be sensitive to arbitrary assumptions |
| allow "what-if" experiments (interventions, policies) | usually no analytical results; need many simulation runs |
| connect micro-level behaviour to macro-level structure | validation is hard: many different rules can produce the same macro patterns |

Statistical alternatives such as **stochastic actor-oriented models** (Snijders) combine the agent-based idea with estimation from panel data.

![Left: noisy density around a dashed level. Right: dots following a decaying exponential curve.](fig/appendix-mathematical-definition-evolving-social-p02-1.svg)

*Figure 1. The dialogue's dynamic Erdős–Rényi model: every possible edge appears with probability a and disappears with probability b each step. The density fluctuates around a/(a+b) (left) while each edge forgets its past at rate (1 − a − b)$`^τ`$ (right).*


## Prompt 3

**Zvi:** **Network dynamics and behavior:**

-  Discuss the factors that might drive the evolution of a social network, leading to changes in $`V_i`$ and $`E_i`$.

-  Describe a situation where understanding the dynamics of an evolving network can lead to predictive insights.

-  How can studying the evolution of a network help with identifying influential nodes or understanding the spread of information?

**Claude:**

**What drives changes in $`V_i`$ and $`E_i`$.**
- **Changes in nodes:**
  - demographic events (birth, death, migration);
  - joining or leaving an organisation or platform;
  - entry and exit of characters in a story.
- **Changes in edges:**
  - **endogenous structural mechanisms**: triadic closure (friends of friends connect); reciprocity (A follows B, so B follows A); preferential attachment (popular nodes attract more ties); structural balance (resolving tensions in triangles such as "the enemy of my friend");
  - **homophily and influence**: similar people connect, and connected people become similar;
  - **focus constraints**: shared contexts (school, workplace, neighbourhood, a scene in a play) create opportunities for ties;
  - **external shocks**: wars, pandemics, mergers, a new technology or platform rule, a change of plot;
  - **costs and decay**: ties need maintenance; without interaction they weaken and disappear;
  - **algorithms**: on platforms, recommendation systems ("people you may know") actively drive tie formation.

**A situation where understanding the dynamics gives predictive insight: link prediction and churn.**
- **Link prediction.** Given the network up to time $`t`$, which new edges will appear? Simple scores (the number of common neighbours, the Adamic–Adar index, Katz similarity) predict future ties much better than chance, because triadic closure is a strong mechanism (Liben-Nowell and Kleinberg 2007). Platforms use this for friend suggestions.
- **Churn.** In telecommunications and online platforms, a user is more likely to leave when their friends have left. Network-based churn models outperform those using individual features only.

**Other examples:**
- predicting the **break-up of a community** from increasing internal polarisation (the classic case is Zachary's karate club, which split into two);
- forecasting the next **outbreak hotspots** from the evolving contact or mobility network.

**Identifying influential nodes and understanding information spread.**
1. **Temporal centrality.** A node is influential if it lies on many **fastest time-respecting paths**, or reaches many others **quickly**. Static centrality can be misleading. A hub that is active only once, early, matters less than a moderately connected node that is active at the right times.
2. **Rising stars and brokers.** Tracking centrality over time reveals who is *becoming* central: future leaders, emerging influencers. It also shows who bridges communities at the moment they are forming.
3. **Spreading.** The evolution of the network determines whether a cascade can percolate. Studying which ties are active when, and how bursty they are, explains why some information spreads explosively while some does not. It also explains why the same seed person succeeds at one time and fails at another.
4. **Feedback.** Information spread itself changes the network: people follow those whose posts they shared, and unfollow those they disagree with. Only an evolving-network view captures this co-evolution.


## Prompt 4

**Zvi:** **Applications and implications:**

-  Consider online social media platforms. How have they provided vast datasets for studying the evolution of social networks?

-  Discuss potential challenges in modeling and analyzing evolving social networks.

-  Describe how the mathematical insights from evolving networks might be applied in areas like marketing, epidemiology, or disaster response.

**Claude:**

**Online platforms as datasets.** Online social media provide unprecedented datasets:
- **Scale.** Billions of users and interactions, versus hundreds in classic sociology studies.
- **Resolution.** Every interaction is time-stamped to the second: posts, replies, likes, shares, follows. The network's evolution is recorded continuously, not in occasional surveys.
- **Natural experiments.** Platform changes, outages and policy shifts act as interventions, and some platforms ran controlled experiments (for example, the Facebook voting experiment).
- **Rich node data:** text, images and locations, allowing studies of how network position relates to content and behaviour.

These datasets made possible the discovery of **densification and shrinking diameters** in growing networks (Leskovec et al. 2005), the measurement of four degrees of separation on Facebook, studies of the spread of true and false news on Twitter, and the empirical analysis of evolving university email networks (Kossinets and Watts 2006).

The caveats: **access** has become restricted (API closures, costs), the data are **platform-specific**, and the users are **not a representative sample** of society. What we observe is shaped by the platform's algorithms.

**Challenges in modelling and analysing evolving networks.**
1. **Choosing the time scale.** Windows that are too fine give empty snapshots; too coarse, and order and timing disappear. Results can change qualitatively with the window.
2. **Missing data and sampling.** Partial observation, users who are inactive but still present, ties that exist offline but not online.
3. **Defining identity over time.** How do you match communities between snapshots ("community tracking")? When is a split a new community?
4. **Non-stationarity.** The rules themselves change (platform design, social norms), so a model fitted to one period may fail in the next.
5. **Causality.** Distinguishing homophily from influence, or the effects of the platform from the effects of users, is very hard without experiments.
6. **Computation.** Temporal paths, centrality and motifs are more expensive than their static counterparts, and the data are huge.
7. **Privacy and ethics.** Detailed temporal data are highly identifying.

**Applications of the mathematical insights.**
- **Marketing.**
  - Timing campaigns to when key users are active.
  - Seeding products with users who are central in the *current* network, not the historical one.
  - Predicting adoption cascades with temporal diffusion models.
  - Influence-maximisation algorithms adapted to dynamic graphs.
- **Epidemiology.**
  - Temporal contact networks give more accurate estimates of $`R_0`$ and of the effect of interventions (school closures, quarantine).
  - The timing and burstiness of contacts changes the epidemic threshold.
  - Mobility networks that evolve daily were essential for forecasting the spread of COVID-19.
- **Disaster response.**
  - Monitoring how communication networks reorganise after a disaster: who becomes a hub of information, which communities are cut off.
  - Mobile-phone networks reveal population displacement within days, as after the 2010 Haiti earthquake.
  - Real-time evolving networks of reports guide rescue and aid.

In all three cases, the same mathematical object (a time-ordered sequence of graphs, or a time-stamped contact list) and the same concepts (time-respecting paths, temporal centrality, dynamic models) apply.


## Prompt 5

**Zvi:** **Evolving social network as a function:** How can you represent the dynamic nature of evolving social networks using a functional approach? Can you describe the advantages and disadvantages of this approach compared to the definition of evolving social networks as a sequence of graphs?

**Claude:**

**The functional approach.** Instead of a list of snapshots, define the evolving network as a **function of time**:
```math
\mathcal G:\ T\longrightarrow\mathbf{Graph},\qquad t\mapsto G(t)=(V(t),E(t)),
```
where $`T`$ is a time domain: discrete ($`\mathbb N`$), continuous ($`\mathbb R`$), or a set of intervals. More concretely, fix a universe of possible nodes $`V`$ and define **presence functions**:
```math
\nu:V\times T\to\{0,1\}\ (\text{node presence}),\qquad\varepsilon:V\times V\times T\to\{0,1\}\ \text{or}\ \mathbb R_{\ge0}\ (\text{edge presence or weight}).
```
This is the formalism of **time-varying graphs** (Casteigts et al. 2012). Equivalently, the adjacency matrix becomes a matrix-valued function $`A(t)`$. One can then ask about the **regularity** of $`t\mapsto A(t)`$ (continuity, piecewise constancy, smoothness of the weights), or define derivatives $`dA/dt`$ for weighted networks.

**Advantages over a sequence of graphs:**
1. **Unifies discrete and continuous time.** Snapshots are just samples of the function, $`G_i=\mathcal G(t_i)`$. Time-stamped contacts are a function that is nonzero at isolated instants or intervals. One framework covers both.
2. **No arbitrary windowing.** The full temporal information is kept. Aggregation becomes an explicit operation, an integral of $`\varepsilon`$ over a window, rather than a hidden choice.
3. **Natural for analysis.** Concepts from analysis and dynamical systems apply: rates of change, differential equations for edge weights ($`\dot A=F(A)`$), spectral properties of $`A(t)`$ as functions of time, and continuity and stability of network measures. That makes it possible to state theorems, such as "if the presence functions change slowly, the centrality changes slowly".
4. **Asynchronous events.** Nodes and edges can change at different, irregular times without forcing them onto a common grid.
5. **Elegant time-respecting paths.** A journey is a sequence of edges $`e_k`$ with times $`t_k`$ such that $`\varepsilon(e_k,t_k)=1`$ and $`t_k`$ is non-decreasing.

**Disadvantages:**
1. **Abstraction versus data.** Real data are discrete and finite (logs, surveys). The function must be **inferred** (interpolated) between observations, which introduces assumptions: is a friendship present between two surveys?
2. **Computation.** Algorithms ultimately operate on discrete representations. The functional view must be discretised, by event lists or snapshots, to compute anything.
3. **Node identity.** A fixed universe $`V`$ with presence functions assumes we know all potential nodes and can match them over time. With anonymous or changing identities, this is unclear.
4. **Too general.** An arbitrary function from time to graphs has no structure. Useful results require restrictions (piecewise constancy, bounded rates of change, periodicity), which bring back some of the discreteness.
5. **Intuition and communication.** A sequence of pictures (snapshots) is easier to visualise and explain, for example to historians or social scientists, than a function into the space of graphs.

**In practice** the two views complement each other. The functional definition is the **mathematical model**: the true, possibly continuous history. The sequence of graphs is the **observation and computation**: samples of that history. Being explicit about how the samples relate to the function (the sampling times, windows and interpolation) is what prevents artefacts in analysis.

![Three circular graphs of 20 vertices with slightly different edge sets; new edges in orange.](fig/appendix-mathematical-definition-evolving-social-p05-1.svg)

*Figure 2. An evolving social network represented as a function from time to graphs on the same vertex set. Between snapshots some ties dissolve and new ones (orange) form.*
