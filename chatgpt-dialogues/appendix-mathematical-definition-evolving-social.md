# Mathematical Definition of Evolving Social Networks

*Mathematical Background Using AI Prompts — Mathematical Definition of Evolving Social Networks*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1 — Basics of evolving networks

### 1.1

**Zvi:** Define an evolving social network in the context of graph theory. How does it differ from a static network?

**ChatGPT:**

Suppose we recover three dated letters. On Monday Ada writes to Ben, on Tuesday Ben writes to Clara, and on Wednesday Clara writes to David. Could an idea from Ada have reached David? Now exchange the dates of the first and last letters. The list of correspondents remains identical, but our answer changes.

A static directed graph $G=(V,E)$ records people and ordered pairs of correspondents. An evolving network gives us a graph $G_i=(V_i,E_i)$ at each time $t_i$, or a record of dated events from which we can construct those graphs. In the letters example I'll use the day of receipt and assume immediate delivery for simplicity.

The union of the daily graphs answers “Who ever wrote to whom?” To ask who could have learned something by Wednesday we must retain the order. A static graph can carry that information too if we explicitly make time part of the vertex labels.

### 1.2

**Zvi:** Discuss the significance of nodes ($V_i$) and edges ($E_i$) in the representation of a network at time $t_i$.

**ChatGPT:**

Think of $V_i$ as the roster of people eligible to participate at time $t_i$. For directed relationships, $E_i$ is a subset of $V_i\times V_i$. Membership in the roster and participation in an exchange are separate facts.

On Tuesday we might have $V_2=\{A,B,C,D\}$ and $E_2=\{(B,C)\}$. Ada and David are isolated in this snapshot. If I created the roster solely from names on Tuesday's letter, I would report two participants and a directed density of $1/2$. With all four eligible people and no self-links, the density is $1/12$. One letter, two rather different descriptions of activity.

In an archive I would distinguish a person known to be absent from one for whom the relevant records are missing. A zero in an adjacency matrix cannot make that distinction by itself.

### 1.3

**Zvi:** Explain the difference between discrete-time and continuous-time evolving networks. How might they be represented differently?

**ChatGPT:**

A discrete-time model might give us one graph per day. A continuous-time model allows events at arbitrary times, for instance a letter received at 09:10 and a reply sent at 09:35. It can store a list of timestamped events or intervals such as $[a,b)$ for the duration of a committee appointment.

The important distinction is what happens between observations. Suppose Ben writes to Clara at 09:10 and hears from Ada at 09:35 on the same day. A daily graph includes both arrows. Allowing arbitrary forwarding inside the day creates a route that the clock rules out. Prohibiting all same-day forwarding would miss a legitimate route if the times were reversed.

If the source gives only dates, I would report which paths are possible under some ordering of tied events and which survive every admissible ordering. Giving a date an invented hour would make the model more precise than the evidence.

### 1.4

**Zvi:** Describe a real-world scenario where capturing the evolution of a social network is crucial for understanding its dynamics.

**ChatGPT:**

Imagine a historian trying to establish whether an editor supplied an anonymous pamphlet's central argument. The editor sent a draft to a translator on 4 May. The translator wrote to the printer on 6 May. The pamphlet appeared on 10 May. At first glance the chronology looks excellent.

Now suppose the printer's ledger shows that the relevant sheet was printed on 3 May. The publication date allowed a route that the production date excludes. The later letters might still explain changes in a preface printed separately.

I would therefore build a timeline with both communication events and the dates when particular passages became fixed. The deadline belongs to the claim being investigated. A network that can explain how readers interpreted the pamphlet may be too late to explain how its author composed it.

## Prompt 2 — Models for evolving networks

### 2.1

**Zvi:** Introduce the concept of temporal networks. How do they emphasize timing and sequencing in network evolution?

**ChatGPT:**

A temporal network records when a link is available. A **time-respecting path** follows successive links in an order that permits the traveller or message to use them. For the letters below, a recipient can retain an idea and forward it on a later day. I require strictly increasing contact times.

![In the first history the contacts occur in the order A to B, B to C, C to D. In the second history they occur in reverse order. Only the first carries news from A to D.](figures/letter-order.svg)

*Time runs to the right. A vertical arrow represents one letter on that day. A horizontal line shows the passage of time for one person.*

In the second history Ada can reach Ben, and Ben could have reached Clara with a message of his own. Ada cannot reach Clara through Ben because his opportunity has passed. That is a small counterexample to transitivity of temporal reachability when each journey can start at the beginning of the observation period.

We can recover ordinary path reasoning by making separate vertices for Ben on different days and adding forward waiting edges. There is no edge from Wednesday's Ben back to Tuesday's Ben.

### 2.2

**Zvi:** Describe the dynamic Erdős–Rényi model. How does it use probabilistic methods to characterize network evolution?

**ChatGPT:**

One version redraws every potential edge independently with probability $p$ at each tick. It produces the familiar Erdős–Rényi distribution in each snapshot, but knowing that two people were connected yesterday tells us nothing about today. To model persistence, give each potential edge its own independent two-state Markov chain.

Let $a$ be the probability that an absent edge appears in one step and $b$ the probability that a present edge disappears. If $p_t$ is the probability of presence, conditioning on yesterday gives

$$
p_{t+1}=a(1-p_t)+(1-b)p_t=a+(1-a-b)p_t.
$$

At equilibrium, gains equal losses, so $p_*=a/(a+b)$ when $a+b>0$. With $a=0.02$ and $b=0.08$, one fifth of the potential edges are present on average at equilibrium. A present edge survives the next step with probability 0.92. Its expected uninterrupted run is $1/b=12.5$ time steps, including the first.

Now take $a=0.2$ and $b=0.8$. The equilibrium density is still one fifth, but the expected run is only 1.25 steps. An observer given a single equilibrium snapshot cannot distinguish these two models by any graph statistic. Two successive snapshots are already informative.

### 2.3

**Zvi:** Explain agent-based models in the context of evolving social networks. What are the advantages and limitations of such models?

**ChatGPT:**

In an agent-based model we describe how individuals act and let the network emerge from their interactions. Imagine scholars with a limited correspondence budget. Each week a scholar can reply to an existing contact, approach someone recommended by a colleague or search outside the current circle. Unanswered relationships can lapse.

Introductions tend to close triangles. Occasional outside contacts can link distant groups. A finite budget means a new correspondence may displace an older one. These consequences arise together even though no scholar computes the network's global clustering coefficient.

The advantage is that we can ask what would change if introductions became cheaper. The weakness is that several stories can produce the same clusters. Scholars attending the same seminar could meet independently without any introductions. I would compare the models on evidence they predict differently, such as whether a new tie tends to follow a dated recommendation after accounting for shared attendance.

## Prompt 3 — Network dynamics and behavior

### 3.1

**Zvi:** Discuss the factors that might drive the evolution of a social network, leading to changes in $V_i$ and $E_i$.

**ChatGPT:**

A change in $V_i$ might reflect recruitment, retirement or a change in the boundary of our study. A change in $E_i$ might reflect a new project, a dispute, physical separation or simply a quiet week. When somebody leaves, all their incident edges disappear from the snapshot even if no friendship ended.

Here is a way to separate those effects. Let $U=V_i\cap V_{i+1}$ be the continuing membership. Restrict both edge sets to pairs in $U\times U$. Differences within those restricted sets measure turnover among people eligible at both dates. Count ties involving entrants and departures separately.

Suppose a retiring editor had 40 correspondents and every other relationship remained unchanged. Total edge count falls by 40. Among continuing members the loss is zero. Both numbers are correct. Each describes a different aspect of the institution's history.

### 3.2

**Zvi:** Describe a situation where understanding the dynamics of an evolving network can lead to predictive insights.

**ChatGPT:**

A journal editor might want to anticipate which pairs of researchers will submit their first joint paper next year. At the end of each year, list pairs who have never published together. Score them using only information available then, such as recent shared collaborators and whether their research topics have been converging.

A long-standing common acquaintance and three new common collaborators in the last six months look similar in a cumulative graph if the totals match. The second pattern may indicate a newly forming research group. That is a prediction we can check.

I would train on earlier years and reserve later years for evaluation. If only one pair in a thousand eventually collaborates, predicting “no” for everyone achieves 99.9% accuracy. A more useful comparison is how many of the top 100 predicted pairs actually publish together, relative to a simple ranking by shared collaborators alone.

### 3.3

**Zvi:** How can studying the evolution of a network help with identifying influential nodes or understanding the spread of information?

**ChatGPT:**

Give every potential source the same starting date and deadline. For a source $u$, let $\tau_u(v)$ be the earliest time a message from $u$ could reach $v$, with infinity for an unreachable person. Count the other people with $\tau_u(v)$ no later than the deadline. This gives a time-dependent measure of potential reach.

In the first history in our figure, Ada can reach three others by Wednesday. In the second she reaches only Ben. Her aggregate out-degree is one in both cases. Her opportunity changes because of what *other people* do after receiving her letter.

To study intermediaries, remove Ben's contacts and recompute Ada's reach in the first history. It drops to zero. That establishes dependence on Ben under the recorded schedule. A historical claim that Ben persuaded Clara would still require evidence about the contents of their exchange.

## Prompt 4 — Applications and implications

### 4.1

**Zvi:** Consider online social media platforms. How have they provided vast datasets for studying the evolution of social networks?

**ChatGPT:**

A platform can record several kinds of time-stamped evidence about the same pair of accounts. A follow creates a potentially persistent relationship. A reply records an event. A reshare may identify a particular item moving between accounts. Keeping these layers separate lets us ask whether conversation preceded a follow or began afterwards.

For instance, we could assemble the replies to a public announcement in chronological order, retaining the parent identifier of each reply. That gives a discussion tree when each reply has one recorded parent. The follower network surrounding that tree may contain many cycles and many silent readers.

The public record rarely tells us everything the platform displayed. A missing reply could mean that the person never saw the post, saw it and declined to respond, or responded in a channel absent from the dataset. A large sample does not resolve those alternatives.

### 4.2

**Zvi:** Discuss potential challenges in modeling and analyzing evolving social networks.

**ChatGPT:**

The first problem is identity over time. A renamed account can look like a departure followed by an arrival. A shared organizational account can hide a complete change of personnel. The second problem is observation. If an archive begins in January, a pair's first recorded January letter might continue a friendship of thirty years.

Then there is scale. A million possible participants yield almost a trillion ordered pairs. Storing every pair on every day wastes enormous space when only a small fraction interact. A time-sorted event list supports replay, and occasional saved snapshots let us restart near a date of interest.

I would repeat the main analysis with different time windows, flag uncertain identities, and distinguish missing records from observed inactivity. I would also restrict access to identifiable event histories. A distinctive sequence of meeting times can reveal a person's identity even after names are removed.

### 4.3

**Zvi:** Describe how the mathematical insights from evolving networks might be applied in areas like marketing, epidemiology, or disaster response.

**ChatGPT:**

The same mathematical question arises in all three fields. Which destinations can a message or event reach before a deadline? The meaning of a link and the cost of an error differ.

| Setting | Relevant time information | Useful output |
|---|---|---|
| Marketing | When a recommendation could be seen before an offer expires | Additional distinct audiences reached by a second announcement |
| Epidemiology | Whether recorded contacts occurred during a relevant exposure period | A set of plausible contacts for review, with uncertainty retained |
| Disaster response | When volunteers, vehicles and communication channels are available | Earliest feasible delivery times and locations still unserved |

Suppose a volunteer receives a request at noon. A vehicle left at eleven and another leaves at three. A static map shows both routes, but only the second departure can help. If the package must arrive by two, the correct output is an unmet need. Reporting a route without its timing could conceal precisely the shortage the analysis was intended to reveal.

## Prompt 5 — Evolving social network as a function

### 5.1

**Zvi:** How can you represent the dynamic nature of evolving social networks using a functional approach? Can you describe the advantages and disadvantages of this approach compared to the definition of evolving social networks as a sequence of graphs?

**ChatGPT:**

Let $U$ contain all people who might appear and let $\mathcal G(U)$ be the collection of labelled graphs whose vertex sets are subsets of $U$. An evolving network is a function

$$
G:T\longrightarrow\mathcal G(U),\qquad t\longmapsto (V(t),E(t)).
$$

To represent a particular directed tie, use $a_{uv}(t)=1$ when $(u,v)\in E(t)$ and zero otherwise. Keep a separate presence function for each person so an absent person remains distinguishable from an isolated one.

Here is the mathematical point I would emphasize. **A sequence is already a function.** When $T=\{1,\ldots,m\}$, writing $G(i)$ or $G_i$ changes no information. If the observations have irregular dates, retain the map $i\mapsto t_i$. Otherwise two letters a minute apart and two letters a year apart could occupy consecutive indices with no indication of the difference.

Continuous time lets us express duration directly. For a persistent tie the integral $\int_a^b a_{uv}(t)\,dt$ gives its total active time. But an instantaneous letter occupies zero duration. Integrating an indicator of finitely many sending instants would give zero even for a prolific writer. For letters use a counting function $N_{uv}(t)$, the number sent through time $t$. Then $N_{uv}(b)-N_{uv}(a)$ counts letters in $(a,b]$.

Snapshots are convenient for matrix calculations and comparison. Functions make the time domain and the meaning of duration explicit. Neither representation recovers events lost between observations. The decisive choice is whether we intend to measure how long a relationship lasted or how often something happened.

[Dialogue index](README.md)
