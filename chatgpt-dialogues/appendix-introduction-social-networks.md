# Introduction to Social Networks

*Mathematical Background Using AI Prompts — Introduction to Social Networks*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1 — Basics of social networks

### 1.1

**Zvi:** Define a social network. How do online social networks differ from traditional social networks?

**ChatGPT:**

Imagine six scholars who meet at a conference. A registration list tells us who attended. A social network tells us something about the relationships among them. We might record who asked whom for advice, who later exchanged letters, or who collaborated on a paper. Each choice gives us a different network on the very same people.

Online platforms let people maintain ties across distance, follow strangers without reciprocation, and address large audiences at once. They also record particular actions with unusual precision. An offline conversation may leave no record at all. Yet a recorded follow can outlive the interest that prompted it. If we want to measure trust, neither sharing a conference table nor clicking a button settles the matter.

### 1.2

**Zvi:** Describe the relationship between social networks and digital history.

**ChatGPT:**

A digital historian can reconstruct relationships from records that were never intended to describe a network. Suppose two scientific societies each claim to have introduced a new idea into a city. Dated letters might reveal that a translator corresponded with members of both societies months before either published the idea.

I would retain the date, archive reference and passage behind each proposed connection. Then a reader can check whether the translator actually discussed the idea, merely arranged a meeting or appeared only in a postscript. The graph helps locate an overlooked person. Reading the letters tests the historical claim.

There is a further complication. A family that preserved every incoming letter may look unusually influential. A comparison with the senders' surviving records helps separate the history of correspondence from the history of preservation.

### 1.3

**Zvi:** Explain the concepts of nodes and edges in the context of social network graphs.

**ChatGPT:**

A node represents one entity under a declared rule of identity. If a scholar signs letters with a pen name, deciding whether to merge the two names affects the graph before we calculate anything. An edge represents one specified relationship. An arrow from A to B might mean that A sent B at least one letter during the year. A weight of seven could record seven letters.

Let's use a small example throughout. We will ignore direction for the moment and join two people if either wrote to the other. A, B and C all correspond with one another. So do D, E and F. Only C and D correspond across the groups.

![Two triangles ABC and DEF joined by the single edge CD.](figures/correspondence-bridge.svg)

*Illustrative correspondence network. Each line records at least one exchange. The highlighted line is the only connection between groups.*

There are six nodes and seven edges. We can see immediately that a letter from A could reach F through intermediaries. Whether it actually did depends on dates and contents that we left out.

### 1.4

**Zvi:** How has the rise of the internet and digital technology influenced the growth and significance of social networks and digital history?

**ChatGPT:**

The internet changed both how relationships form and what historians can observe. A scholar can publish a draft, hear from a reader abroad and begin a collaboration without a prior introduction. A public reply can also make the exchange visible to a third person who joins the conversation. The audience becomes part of the process that creates the network.

For a historian, timestamps and linked replies make it possible to follow an argument almost minute by minute. But imagine a platform adding a one-click sharing feature halfway through our study. A surge in recorded sharing might reflect a cheaper action, a new way of recording it, or greater enthusiasm for the subject.

I'd mark that interface change on the timeline and compare sharing with another measure, such as independent discussions of the work. A digital archive has its own history, and that history enters our measurements.

## Prompt 2 — Structure and patterns in social networks

### 2.1

**Zvi:** Describe the six degrees of separation theory. How does it relate to the concept of network diameter?

**ChatGPT:**

The six degrees idea is that surprisingly short acquaintance chains can connect ordinary people. The classic forwarding experiments added a constraint that a graph drawn on paper hides. Each participant had to choose the next acquaintance without seeing the complete network. Finding a short route with local knowledge is a different achievement from proving that one exists.

In our diagram, A can reach F in three steps through C and D. No pair is farther apart, so the diameter is three. Among the 15 unordered pairs, seven are adjacent, four are two steps apart and four are three steps apart. The mean distance is therefore $(7+8+12)/15=1.8$.

Diameter measures the most distant pair. A claim about typical chains gives no universal bound on that maximum. And if the bridge disappears, some pairs become unreachable. Reporting a mean only for reachable pairs would then give 1, even though the two groups have lost contact entirely.

### 2.2

**Zvi:** Define centrality in a network. Why might centrality be an important metric for influencers or key players in a network?

**ChatGPT:**

Centrality assigns a score to a node's position relative to others. The word “central” becomes useful once we say what work that position is supposed to accomplish. A speaker wants a large immediate audience. A mediator wants access to groups that seldom communicate. A courier may care about reaching everyone quickly.

In the diagram C lies inside every shortest path from either A or B to any of D, E and F. That gives C six unordered pairs for which it acts as an intermediary. D has the same score. This count is called unnormalized betweenness here because each relevant shortest path is unique.

If the question is who could interrupt communication between the societies, these two people deserve attention. To decide who persuaded anyone, we would need evidence about what they said and how others reacted.

### 2.3

**Zvi:** Explain how degree centrality measures a node's importance in a network. Discuss its limitations in directed or weighted networks.

**ChatGPT:**

Degree counts distinct neighbours. In our six-person example C has three and A has two. Dividing by the five possible neighbours gives normalized degrees of 0.6 and 0.4. If everyone forwards a notice to every neighbour exactly once, degree tells us how many direct recipients the first round can reach.

Now restore the arrows. A person who writes to fifty people and receives one reply could have out-degree fifty and in-degree one. Calling that person “highly connected” leaves the reader guessing whether we mean broadcaster or sought-after correspondent.

Weights expose another ambiguity. Fifty letters to one friend produce outgoing strength fifty and out-degree one. One letter each to fifty friends produces the same strength and fifty times the degree. The first pattern might sustain a collaboration. The second distributes invitations widely.

### 2.4

**Zvi:** Analyze how the PageRank algorithm ranks nodes based on their influence. How does it differ from other centrality measures in handling directed networks?

**ChatGPT:**

PageRank imagines a reader moving along directed links. At each step the reader follows an outgoing link with probability $\alpha$ and otherwise jumps to a node chosen from a probability distribution $v$. If a node has no outgoing links, let the reader jump according to $v$ there too. With $P$ the resulting row-stochastic link matrix, the stationary column vector satisfies

$$
r=\alpha P^\top r+(1-\alpha)v.
$$

Imagine two equally ranked editors. One recommends only your article. The other lists a hundred articles, including yours. With equal link weights, the first passes a hundred times as much of the link-following contribution to you. An in-degree count gives you one vote from each.

For $0<\alpha<1$ the jump term keeps the iteration from depending on where the reader started. The interpretation still hinges on arrow direction. If A follows B, following the arrow rewards B with attention. A message posted by B may travel the other way, toward A.

### 2.5

**Zvi:** Describe the principle behind eigenvector centrality and its ability to capture the influence of a node’s neighbors. What types of networks benefit most from this measure?

**ChatGPT:**

Eigenvector centrality asks us to value a neighbour in proportion to that neighbour's own score. For an undirected adjacency matrix $A$, choose a nonnegative leading eigenvector satisfying $Ax=\lambda x$. In our connected example, symmetry gives the four outer scholars a common score $a$ and C and D a common score $b$.

An outer scholar knows one outer scholar and one bridge scholar. Each bridge scholar knows two outer scholars and the other bridge scholar. Hence

$$
\lambda a=a+b,\qquad \lambda b=2a+b.
$$

Eliminate $\lambda$ to get $b^2=2a^2$. The bridge scholars score $\sqrt{2}$ times as highly as their outer neighbours. Degree would give a ratio of $3/2$.

This measure makes sense when association with prestigious partners itself confers prestige. It can be misleading in disconnected networks, where a component with a smaller leading eigenvalue may receive zero score despite having important local figures.

### 2.6

**Zvi:** Compare and contrast degree centrality, PageRank, and eigenvector centrality in identifying influential nodes in a social network. When is each measure most effective?

**ChatGPT:**

We can compare all three on the same drawing. Treat every line as two opposite arrows and use uniform jumps with $\alpha=0.85$. Normalize every score so the six scores in each column sum to one.

| Scholar | Share of total degree | PageRank | Eigenvector share |
|---|---:|---:|---:|
| Each of A, B, E, F | 0.1429 | 0.1460 | 0.1464 |
| Each of C, D | 0.2143 | 0.2080 | 0.2071 |

The rankings agree here, so this graph alone would make the choice look unimportant. Now imagine that D begins recommending a hundred additional people. C still has exactly the same direct neighbours. D's PageRank contribution to C is now divided among many more recipients. Eigenvector centrality on incoming links has no corresponding division by the sender's out-degree.

Use degree for direct reach, PageRank for attention divided among outgoing choices, and eigenvector centrality for recursively valued association. For the very different question of who connects the societies, I would return to betweenness.

### 2.7

**Zvi:** Explain the concept of a scale-free network. How is it relevant to real-world social networks?

**ChatGPT:**

In a scale-free model the probability of degree $k$ follows a power law over a specified range, $P(K=k)\propto k^{-\gamma}$. For example, with exponent three, doubling the degree divides the probability mass at that particular degree by eight. The same ratio holds whether we compare 10 with 20 or 100 with 200, provided all four values lie in the fitted range.

Social networks often have many people with few ties and a small number with very many. That observation alone fits several distributions. A lognormal distribution or a power law with a cutoff can also produce conspicuous hubs. A six-person drawing tells us virtually nothing about the tail.

For a large archive I would report where the proposed tail begins, how many observations remain there and how well rival models fit. I would also ask whether prolific correspondents had longer careers. Unequal time to accumulate letters can create apparent hubs without any special preference for already popular people.

## Prompt 3 — Dynamics and evolution of social networks

### 3.1

**Zvi:** Describe how weak ties might be more influential than strong ties in the dissemination of information across a network.

**ChatGPT:**

Suppose C and D exchange a single holiday greeting each year, while A and B speak every day. A job opening mentioned by B may already be known to everyone in the first group. If C mentions it to D, three people can hear something genuinely new. The rare exchange has an advantage because its recipients have different sources of information.

This is the intuition behind Granovetter's argument about weak ties. Tie strength describes the relationship. A bridge is defined by what happens to connectivity when we remove the edge. In our example we deliberately made one edge both weak and a bridge. Either property could occur without the other.

Now change the message from a job announcement to a request to relocate for the job. Awareness may cross a weak tie quickly. Acting on the information may require confirmation from people the recipient trusts.

### 3.2

**Zvi:** What are some factors that can lead to the growth or decay of a network?

**ChatGPT:**

A network grows when participants enter or relationships form. It can shrink through departure, inactivity or the dissolution of ties. These processes need separate counts. A society could recruit twenty members and lose twenty veterans in a year. Its headcount would be unchanged even if it lost most of its cross-disciplinary contacts.

Consider a conference that brings two communities together. Introductions create new ties. Repeated projects may sustain them, while the end of a grant can remove the reason for regular contact. The network may retain the people long after the exchanges stop.

For dated correspondence I would plot active people, newly observed pairs, returning pairs and disconnected groups. Then I'd repeat the calculation with different definitions of inactivity. A scholar who writes once a year disappears eleven times in a monthly analysis.

### 3.3

**Zvi:** Explain the phenomenon of homophily in social networks.

**ChatGPT:**

Homophily is the tendency for similar people to be linked more often than an appropriate comparison would predict. The comparison matters. Suppose ninety historians and ten physicists attend a meeting. Even if everyone chooses one of the other participants uniformly, a historian has probability $89/99$ of choosing another historian. Ninety percent same-field contacts among historians would hardly be surprising.

Now suppose the two disciplines meet in different rooms. Shared space gives another reason for same-field ties. We could compare partners within sessions, then ask whether similarity still predicts contact among people who had comparable opportunities to meet.

A final complication is timing. If two researchers adopt the same methods after working together, their later similarity could reflect influence. To study partner choice, measure their similarities before the collaboration begins.

### 3.4

**Zvi:** How can the study of network dynamics provide insights into the spread of behaviors, trends, or even diseases?

**ChatGPT:**

Return to the route A–C–D–F. Suppose A tells C on Monday, C talks to D on Tuesday, and D sees F on Wednesday. The story can travel in that order. Reverse the three dates and the aggregate graph stays exactly the same, yet F cannot receive Monday's news along those contacts in a single pass.

For an idea, we might distinguish seeing it once from hearing independent endorsements. For a behaviour, we might ask when adoption becomes visible to others. For a disease, a recorded social tie may have little relevance unless it represents the appropriate kind of contact during the relevant period.

I would begin with a timeline and ask who could have been reached by a specified date. Then I would compare that set with actual observations. Being reachable is a necessary condition for this proposed route of transmission. It is weak evidence that the route was actually used.

## Prompt 4 — Applications and implications

### 4.1

**Zvi:** How are businesses leveraging social networks for marketing and outreach?

**ChatGPT:**

A business can use networks to discover which communities a message reaches, where questions recur and which customers introduce a product to new groups. A small publisher, for example, might send review copies to a handful of instructors in different disciplines. Ten reviewers with almost identical audiences may expose fewer new readers than three reviewers in separate fields.

The difficult part is measuring what the outreach changed. People who use a referral link often already have an interest in the book. Counting every purchase after a click as a new sale caused by the campaign would overstate its effect.

One approach is to compare similar groups offered the campaign at different times, with the timing assigned randomly where practical. Measure additional orders and new audiences, and check whether recommendations crossed between groups. The same connections that help the campaign travel can complicate its evaluation.

### 4.2

**Zvi:** Discuss the role of social networks in shaping public opinion and influencing political dynamics.

**ChatGPT:**

Social networks influence which issues people encounter and what they believe other people think. Imagine a local council considering a new bus route. A resident sees the same objection shared by twelve neighbours. It may feel like twelve independent reports even if every share traces back to one mistaken reading of the timetable.

A network analysis can separate original accounts from repetitions and show which communities encountered the correction. It can also reveal coordination around a meeting or petition. These are distinct outcomes. People may attend because friends invited them while retaining their previous opinions.

To estimate public support I would compare the discussion with a representative survey or another independent measure. Frequent posters, silent readers and residents absent from the platform have very different chances of appearing in a count of messages.

### 4.3

**Zvi:** What are some privacy concerns associated with online social networks, and how are they being addressed?

**ChatGPT:**

A network record can disclose information about someone who never posted anything. A photograph identifies a meeting, a contact list links two households, and a pattern of repeated interactions may reveal membership in a sensitive group. Even a table stripped of names may expose the only person connecting two small communities.

For our six scholars, replacing C's name with a number would offer little protection to a reader who already knows which scholar exchanges letters with the second society. That reader can use the structure itself as an identifier.

Practical protections include collecting fewer fields, shortening retention periods, restricting access to detailed records and publishing only the summaries needed for the research question. For public statistics, differential privacy can bound what one contribution reveals under a specified definition of neighbouring datasets. Protecting one edge and protecting a person's entire set of ties are different promises. A responsible release should say which one it makes.

### 4.4

**Zvi:** Describe how social networks can be harnessed for social good, citing examples of positive social change instigated through these platforms.

**ChatGPT:**

The 2014 ALS Ice Bucket Challenge made a chain of invitations visible. Participants posted a video and nominated others, creating routes for awareness and donations across circles of friends. If we wanted to evaluate the campaign, the number of videos would measure participation. Donations received and research supported would tell us more about its consequences.

Another example is the use of Ushahidi after the 2010 Haiti earthquake. Reports from affected communities and the work of remote volunteers helped turn scattered messages into mapped requests. Here the important network linked people who could describe needs, translate messages, verify locations and convey information to responders.

The two cases suggest different goals for network design. A fundraising invitation benefits from many independent paths. An urgent request needs a reliable route to someone who can act and a way to record that it has been handled. In either case I'd follow the story one step beyond the last visible share.

[Dialogue index](README.md)
