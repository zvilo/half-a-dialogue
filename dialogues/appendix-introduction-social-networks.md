# Introduction to Social Networks

*Mathematical Background Using AI Prompts — Social Networks*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** **Basics of social networks:**

-  Define a social network. How do online social networks differ from traditional social networks?

-  Describe the relationship between social networks and digital history.

-  Explain the concepts of nodes and edges in the context of social network graphs.

-  How has the rise of the internet and digital technology influenced the growth and significance of social networks and digital history?

Next, we provide some prompts on the structure of social networks.

**Claude:**

**Defining a social network.** A social network is a set of **actors** (people, groups, organisations, characters in a story) together with the **relationships** between them: friendship, kinship, communication, collaboration, conflict. Mathematically it is a **graph** $`G=(V,E)`$, possibly directed, weighted and time-dependent.

**Online versus traditional social networks.**

| | traditional (offline) | online |
|---|---|---|
| ties | face-to-face; limited by geography and time | cheap to form and maintain; global |
| size | personal networks of roughly 150 meaningful contacts ("Dunbar's number") | thousands of "friends" or followers, but most ties weak |
| observation | surveys, interviews, archives; small samples | digital traces of every interaction; billions of nodes |
| structure | mostly symmetric (friendship) | often asymmetric (following); mediated by platform algorithms |
| dynamics | slow, hard to measure | time-stamped, continuously evolving |

The key difference for research: online networks **record themselves**. The platform's ranking and recommendation algorithms also shape which ties form and what information flows, so the network is co-produced by its users and its software.

**Social networks and digital history.** Historians have always reconstructed networks: correspondence, trade, families, courts. What is new:
1. **Digitised archives** (letters, newspapers, parliamentary records, Wikipedia) let us build historical networks at scale. Examples are the "Republic of Letters" correspondence networks of early modern Europe, or networks of characters in literature and drama.
2. **Born-digital history.** Today's social media are tomorrow's historical archive. A future historian of the 2020s will study timelines and retweet networks the way we study letters.
3. **Methods transfer.** Centrality, community detection and network evolution let historians ask quantitative questions: who was the broker between factions? When did a community split? Analysing narratives (plays, novels, chronicles) as evolving social networks is a natural meeting point of the two fields (Lotker 2021).

**Nodes and edges.**
- **Nodes (vertices)** are the actors. They can have attributes: age, gender, role, location.
- **Edges (links)** are the relationships between pairs of actors. They can be:
  - **undirected** (friendship, co-authorship) or **directed** (follows, sends a letter to, gives an order to);
  - **binary** or **weighted** (number of messages, strength of a tie);
  - **signed** (positive or negative: alliance versus enmity);
  - **time-stamped** (when the interaction happened).

  The choice of what counts as an edge is the most important modelling decision. It determines everything that follows.

**The internet and digital technology.**
- **Growth.** Platforms reached billions of users within two decades. Facebook alone has about 3 billion monthly users. Social networks became an infrastructure of daily life, commerce and politics.
- **Measurement.** For the first time, the "social graph" of a large part of humanity can be measured, which created computational social science. A 2011 study of the entire Facebook graph found average distances of about 4.7 (Backstrom et al. 2012).
- **Significance for history.**
  - Digitisation of the past (scanning archives) and digital recording of the present make large-scale, network-based history possible.
  - It also raises new questions: archiving ephemeral content, privacy, platform control of data, and the bias of what gets preserved.


## Prompt 2

**Zvi:** **Structure and patterns in social networks:**

-  Describe the six degrees of separation theory. How does it relate to the concept of network diameter?

-  Define centrality in a network. Why might centrality be an important metric for influencers or key players in a network?

-  Explain how degree centrality measures a node's importance in a network. Discuss its limitations in directed or weighted networks.

-  Analyze how the PageRank algorithm ranks nodes based on their influence. How does it differ from other centrality measures in handling directed networks?

-  Describe the principle behind eigenvector centrality and its ability to capture the influence of a node’s neighbors. What types of networks benefit most from this measure?

-  Compare and contrast degree centrality, PageRank, and eigenvector centrality in identifying influential nodes in a social network. When is each measure most effective?

-  Explain the concept of a scale-free network. How is it relevant to real-world social networks?

Next, we provide introductory prompts on dynamic, evolving social networks.

**Claude:**

**Six degrees of separation and the network diameter.** The idea is that any two people in the world are connected by a short chain of acquaintances, typically about six steps.
- It comes from **Milgram's experiment** (1967; Travers and Milgram 1969). People in Nebraska were asked to forward a letter to a target in Boston through acquaintances. The chains that arrived had a median of about 5 intermediaries.
- The 2011 Facebook study measured an average distance of **about 4.7** (Backstrom et al. 2012).

The relation to **diameter**:
- The **diameter** is the **maximum** shortest-path distance between any two nodes.
- "Six degrees" refers to the **typical** (average or median) distance.
- The diameter can be much larger, because of peripheral chains, but the average is what matters for most processes.

Random graphs and small-world models (Watts and Strogatz 1998) explain short distances: with even a few random long-range links, the average distance grows only logarithmically, $`L\sim\ln N/\ln k`$. Kleinberg (2000) added a subtle point. Short paths existing is not the same as people being able to *find* them using only local information, which requires a specific distribution of long-range links.

**Centrality** assigns each node a number measuring its importance in the network. "Important" can mean several things:
- having many connections (degree);
- being close to everyone (closeness);
- lying on many shortest paths (betweenness);
- being connected to important nodes (eigenvector centrality, PageRank).

Centrality matters for identifying **influencers** and key players because:
- they can spread information or products fastest (marketing, public health campaigns);
- they are **brokers** controlling the flow between groups (betweenness);
- their removal fragments the network (resilience, or disrupting criminal networks);
- in historical and literary networks, they identify protagonists and power brokers.

No single measure is "the" importance. The choice depends on the process you care about.

**Degree centrality** is the number of edges at a node, $`C_D(v)=\deg(v)`$, often normalised by $`n-1`$. It measures **immediate** influence: how many people a node can reach directly.

Its limitations:
- **Directed networks.** You must distinguish **in-degree** (popularity, e.g. followers) from **out-degree** (activity, e.g. following). A spam account can have a huge out-degree and no influence.
- **Weighted networks.** Counting edges ignores their strength. "Strength" (the sum of weights) is the weighted analogue, but it mixes many weak ties with few strong ones. Opsahl and colleagues proposed combining the two with a tuning parameter.
- **Locality.** Degree ignores the rest of the network. A node with 10 friends who are isolated is less influential than one with 10 well-connected friends. This motivates eigenvector-type measures.

**PageRank** (Page et al. 1999; Brin and Page 1998) defines a node's importance recursively: a node is important if important nodes point to it. It is the stationary distribution of a **random surfer** who, at each step, follows a random outgoing link with probability $`d`$ (typically 0.85), or jumps to a uniformly random node with probability $`1-d`$:
```math
PR(v)=\frac{1-d}{N}+d\sum_{u\to v}\frac{PR(u)}{\deg^{\text{out}}(u)}.
```

How it handles **directed** networks better than other measures:
1. **Link direction matters.** An endorsement flows from $`u`$ to $`v`$, not back.
2. **Dilution.** A node's influence is divided among its out-links, so a page linking to everything gives little to each.
3. **Teleportation** solves two problems of directed graphs: **dangling nodes** (no out-links) and **sinks** (sets of nodes without exits). It makes the chain irreducible, so the stationary distribution exists and is unique.

Eigenvector centrality on a directed graph can give zero scores to everything outside a strongly connected core, and degree ignores the source's importance. PageRank fixes both.

**Eigenvector centrality** gives node $`i`$ a score proportional to the sum of its neighbours' scores:
```math
x_i=\frac1\lambda\sum_jA_{ij}x_j,\quad\text{i.e.}\quad A\mathbf x=\lambda\mathbf x,
```
where $`\mathbf x`$ is the eigenvector of the adjacency matrix for the largest eigenvalue. For connected undirected graphs, the Perron–Frobenius theorem guarantees it is unique and positive (Bonacich 1987). It captures **influence through connections**: being connected to well-connected nodes counts more than being connected to peripheral ones.

Networks that benefit most:
- **undirected, connected networks** where influence is mutual and transitive: friendship and collaboration networks, alliance networks;
- networks where **status** derives from associations (elite networks, interlocking boards).

It works poorly for directed acyclic or weakly connected networks (scores collapse to zero), and in networks with a strong hub it can concentrate almost all weight on the hub and its neighbours. Variants such as Katz centrality and PageRank add a baseline to fix this.

**Comparing degree, PageRank and eigenvector centrality.**

| measure | captures | best when | weaknesses |
|---|---|---|---|
| degree | direct reach | local influence, quick estimates, huge graphs | ignores the quality of neighbours |
| eigenvector | connections to important nodes | undirected networks of mutual influence (status, collaboration) | fails on directed and disconnected graphs; localises on hubs |
| PageRank | endorsement flowing along directed links, diluted by out-degree | directed networks (web, citations, follower graphs) | depends on damping $`d`$; less natural for undirected ties |

They often agree on the very top nodes. They disagree on nodes with many unimportant neighbours (high degree, lower eigenvector and PageRank) or a few important ones (the reverse). In practice, compute several and examine the disagreements, which are often the most interesting nodes. For **spreading** processes, other measures (k-core, or the expected number of nodes reached in a simulation) can predict influence better than any of these.

**Scale-free networks.** A network is scale-free if its degree distribution follows a power law, $`P(k)\propto k^{-\gamma}`$, typically with $`2< \gamma<3`$. There is no "typical" degree: most nodes have few links, but a few **hubs** have enormously many.
- **Mechanism:** Barabási and Albert (1999) showed that **growth plus preferential attachment** ("the rich get richer": new nodes link preferentially to well-connected nodes) produces a power law with $`\gamma=3`$.
- **Consequences:**
  - extremely short distances, which are "ultra-small";
  - robustness to random failures, but fragility to targeted attacks on hubs;
  - a vanishing epidemic threshold, so diseases and rumours spread easily (Pastor-Satorras and Vespignani 2001).

**Relevance to real social networks, with a caveat.** Many online networks (followers, citations, the web) are heavy-tailed. But a careful statistical study of nearly a thousand networks found that strictly power-law degree distributions are rare. Many are better fitted by log-normal or truncated distributions (Broido and Clauset 2019). Friendship networks also have natural limits on degree (time, cognition). So "heavy-tailed with hubs" is the robust finding, and "exactly scale-free" is often an overstatement.

![Log-log scatter: a straight falling orange series and a narrow blue hump.](fig/appendix-introduction-social-networks-p02-1.svg)

*Figure 1. Degree distributions of two simulated networks of 20,000 people with the same mean degree. Random edges give a narrow Poisson distribution; "rich get richer" growth gives a power law with hubs, like many real social networks.*


## Prompt 3

**Zvi:** **Dynamics and evolution of social networks:**

-  Describe how weak ties might be more influential than strong ties in the dissemination of information across a network.

-  What are some factors that can lead to the growth or decay of a network?

-  Explain the phenomenon of homophily in social networks.

-  How can the study of network dynamics provide insights into the spread of behaviors, trends, or even diseases?

**Claude:**

**Weak ties.** Granovetter's "The Strength of Weak Ties" (1973) argued that **weak ties** (acquaintances) are often more important than strong ties (close friends) for spreading **new information**.
- Your close friends tend to know each other and to know the same things as you. Strong ties form dense, overlapping clusters, so information circulating inside them is **redundant**.
- Weak ties are more likely to be **bridges** to other clusters, connecting you to different social circles with different information.
- Granovetter found that people more often heard about the job they got through acquaintances than through close friends.
- A large experiment on LinkedIn (Rajkumar et al. 2022, Science) confirmed a version of this: moderately weak ties were the most useful for job mobility.

The nuance: for **complex contagions**, behaviours that need reinforcement from several contacts (adopting a costly behaviour, joining a risky movement), clustered strong ties spread things *better* than weak ties (Centola 2010).

**Growth and decay of a network.**
- **Growth:**
  - new members joining, often through existing members (referrals, preferential attachment);
  - triadic closure (friends of friends become friends);
  - homophily (shared interests attract);
  - **network effects** (the more members, the more valuable membership is);
  - external events (a conference, a crisis, a new technology).
- **Decay:**
  - members leaving (migration, death, loss of interest);
  - ties weakening without maintenance;
  - competition from other networks (users moving to a new platform);
  - loss of key hubs or bridges;
  - conflict and polarisation, which split a community;
  - a cascade: once some people leave, the network becomes less valuable to others, who leave too, as happened to MySpace and Friendster.

**Homophily** is the tendency of people to connect with **similar others**: "birds of a feather flock together" (McPherson, Smith-Lovin and Cook 2001). It holds for age, ethnicity, education, religion, political views and interests.
- **Two sources:**
  - **choice homophily**: people prefer similar partners;
  - **induced homophily**: opportunities are structured, since people meet those in the same school, neighbourhood or workplace.
- **Consequences:** segregation of information, echo chambers, reinforcement of inequality (for example the "glass ceiling" effect in networks; Avin et al. 2015).
- **A methodological trap:** similarity between connected people can come from homophily (similar people connect) or **influence** (connected people become similar). The two are very hard to separate in observational data.

**Network dynamics and the spread of behaviours, trends and diseases.**
- **Epidemic models on networks** (SIR and SIS, starting from Kermack and McKendrick 1927) show that the network structure determines whether an outbreak spreads. Hubs and heavy-tailed degree distributions lower the epidemic threshold. Clustering slows spread. Temporal patterns (when contacts happen) matter too.
- **Social contagion.** Obesity, smoking and happiness appear to cluster in networks up to three degrees away (Christakis and Fowler 2007). These findings are debated because of the homophily–influence confound.
- **Information and misinformation.** On Twitter, false news spread farther, faster and more broadly than true news, mainly through people rather than bots (Vosoughi et al. 2018).
- **Interventions.** Network knowledge helps target interventions: vaccinate hubs or "friends of random people" (the friendship paradox), seed products with influential users (Kempe et al. 2003), or identify superspreading events.

The general lesson: **the same individual behaviour can have very different collective outcomes depending on the network**, and the network itself changes in response.


## Prompt 4

**Zvi:** **Applications and implications:**

-  How are businesses leveraging social networks for marketing and outreach?

-  Discuss the role of social networks in shaping public opinion and influencing political dynamics.

-  What are some privacy concerns associated with online social networks, and how are they being addressed?

-  Describe how social networks can be harnessed for social good, citing examples of positive social change instigated through these platforms.

**Claude:**

**Businesses and social networks.**
- **Targeted advertising** uses network and profile data to reach specific audiences.
- **Influencer marketing:** paying well-connected individuals to promote products, based on the idea that peer recommendations are trusted more than ads.
- **Viral and referral campaigns:** rewards for inviting friends, which exploits network effects. Dropbox and PayPal grew this way.
- **Customer service and community building** on social media, and **social listening**, which analyses conversations to measure sentiment and spot trends.
- **Network analytics:** identifying influential customers, predicting churn (people leave when their friends leave), and measuring the spread of adoption.

The research on **influence maximisation** asks which $`k`$ people to target to maximise spread (Kempe, Kleinberg and Tardos 2003). It is NP-hard, but greedy algorithms come provably close.

**Social networks, public opinion and politics.** This is an area of active research and real debate, so it is worth separating findings from claims.
- **Mobilisation.** A 61-million-person experiment on Facebook found that showing users that their friends had voted increased turnout slightly but measurably (Bond et al. 2012). Social networks also helped organise movements such as the Arab Spring and many protest movements since.
- **Information environments.** Studies of Facebook during the 2020 US election found strong **ideological segregation** in exposure to political news, which increased from what the algorithm selected to what users saw and engaged with (González-Bailón et al. 2023). Yet experiments that changed the feed for three months, for example replacing the ranking algorithm with a chronological feed, did **not** significantly change political attitudes or polarisation (Guess et al. 2023). So the platforms shape what people see, but short-term changes to them did not measurably shift opinions.
- **Misinformation** spreads farther and faster than accurate news (Vosoughi et al. 2018). Its effect on beliefs and votes is harder to measure and debated.
- **Concerns raised by researchers and policymakers** include echo chambers, foreign influence operations, micro-targeting (the Cambridge Analytica case, 2018), and the power of platforms to amplify or suppress voices. **Counter-arguments** in the literature note that offline media and partisan identities also drive polarisation, and that many users see little political content at all.

**Privacy concerns and responses.**
- **Concerns:**
  - large-scale collection of personal data and behavioural profiling;
  - third-party access, as in the Cambridge Analytica scandal, where data from millions of Facebook users was harvested through a quiz app;
  - **inference** of sensitive attributes (orientation, health, politics) from likes or network structure, even when users don't disclose them;
  - surveillance, data breaches, and the permanence of posts;
  - re-identification of "anonymised" network data, because network structure itself is a fingerprint.
- **How they are being addressed:**
  - **Regulation.** The EU's General Data Protection Regulation (GDPR, in force since 2018) gives rights to access, deletion and data portability, and requires consent and data minimisation. The EU **Digital Services Act** (2022, fully applicable from 2024) adds transparency and risk-assessment duties for very large platforms. California's privacy law (CCPA/CPRA) and others follow similar lines.
  - **Technical measures:** privacy settings, end-to-end encryption (messaging), differential privacy for data releases, and federated learning.
  - **Platform policies:** restricting third-party API access, and transparency reports.

  Enforcement and the business model (advertising based on data) remain points of tension.

**Social networks for social good.** Some examples:
- **Disaster response.** After the 2010 Haiti earthquake, crowdsourced maps (Ushahidi) combined text messages and social media reports to guide rescuers. Facebook's "Safety Check" lets people report that they are safe during disasters.
- **Public health.** Network-targeted interventions spread health behaviours more effectively. In a randomised trial in Honduran villages, targeting "friends of random people" increased the adoption of health practices (Kim et al. 2015). Social media also spread vaccination information and supported contact tracing.
- **Fundraising and awareness.** The 2014 "Ice Bucket Challenge" raised over 100 million dollars for ALS research in a few weeks. That funding contributed to the discovery of a gene (NEK1) associated with the disease.
- **Civic participation and grassroots movements:** organising volunteers, petitions and community aid. Mutual-aid networks during the COVID-19 lockdowns were organised through local social media groups.
- **Knowledge commons.** Wikipedia is itself a large collaborative social network producing a public good.

Each example also has a darker mirror (misinformation in disasters, online harassment), which is why understanding the network dynamics matters.
