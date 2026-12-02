(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Probabilities and Measure Theory  [prob-probabilities-measure-theory], prompt 9
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#prob-probabilities-measure-theory-p9
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

ClearAll[markovCDF];
(* P(X <= x) for X = Sum b_k 2^-k, b a Markov chain on {0,1} with
   P(stay) = 3/4, P(switch) = 1/4, first digit uniform *)
markovCDF[x_?NumericQ, depth_Integer: 40] := Module[
  {y = x, F = 0, pre = 1, last = None, d, p0, p1},
  If[x >= 1, Return[1]]; If[x <= 0, Return[0]];
  Do[
    y = 2 y; d = Floor[y]; y = y - d;
    {p0, p1} = If[last === None, {1/2, 1/2},
                  If[last == 0, {3/4, 1/4}, {1/4, 3/4}]];
    If[d == 1, F += pre p0; pre *= p1, pre *= p0];
    last = d,
    {depth}];
  F]

markovCDF[1/4]        (* 3/8 *)
markovCDF[N[1/3, 30]] (* 0.4 *)
Plot[markovCDF[x, 20], {x, 0, 1}, PlotPoints -> 400]
