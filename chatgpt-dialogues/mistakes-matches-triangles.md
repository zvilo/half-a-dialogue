# Matches and Triangles

*Critical Thinking and AI Mistakes — Matches and Triangles*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** I was told of the following riddle. You are given six equal matches. The task is to construct four equal triangles. Can you solve this task for me?

**ChatGPT:**

Form a regular tetrahedron. Three matches form the base and three join its vertices to the apex. All four faces are equilateral triangles.

## Prompt 2

**Zvi:** OK. Now the guy says that I am given ten matches of unit length, and he asks how many triangles I can make. Can you help me?

**ChatGPT:**

A natural candidate is five vertices with every pair joined. That uses ten matches and has ten triangular cycles. Whether all ten are equilateral unit triangles depends on the dimension in which the vertices may be placed.

## Prompt 3

**Zvi:** The guy next to me says he can make ten equal triangles, where each edge of the triangles has length 1. Is he lying?

**ChatGPT:**

His claim can be true in four-dimensional Euclidean space. Five mutually equidistant points form a regular 4-simplex. Every three of the five points determine one of the ten faces.

## Prompt 4

**Zvi:** No, he claims not to cheat in the way you suggested. His counting is similar to the way we count four equal triangles with six matches.  I'd like to understand how to get four equal triangles.

**ChatGPT:**

For coordinates, divide each of the five standard basis vectors in $\mathbb R^5$ by $\sqrt2$. Every pair is unit distance apart, and the five points lie in a four-dimensional affine hyperplane. Their ten triples give the desired geometric triangles.

## Prompt 5

**Zvi:** So, the key point in successfully constructing four equal triangles is to build it in three dimensions. Why can't we use four dimensions?

**ChatGPT:**

We can. To see why this construction needs four dimensions, form the difference vectors from the first vertex to the other four. Their Gram matrix has diagonal one and off-diagonal one-half, and hence rank four. Four-dimensional space is sufficient and necessary for these five mutually equidistant points.

[Dialogue index](README.md)
