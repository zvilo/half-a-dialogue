(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Backgammon and Stochastic Dynamic Programming  [graphs-backgammon-stochastic-dynamic-programming], prompt 5
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-backgammon-stochastic-dynamic-programming-p5
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

ClearAll[expVal2];
expVal2[0, 0] = 0;                                   (* base case first *)
expVal2[i_Integer, j_Integer] /; i > j := expVal2[j, i]   (* canonical order, see below *)
expVal2[i_Integer, j_Integer] := expVal2[i, j] = expVal[toState[i, j]]
