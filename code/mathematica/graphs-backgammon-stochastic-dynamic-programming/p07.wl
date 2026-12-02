(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Backgammon and Stochastic Dynamic Programming  [graphs-backgammon-stochastic-dynamic-programming], prompt 7
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-backgammon-stochastic-dynamic-programming-p7
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

expPair[i_, j_] := expPair[j, i]      (* loops forever: (i,j) -> (j,i) -> (i,j) ... *)
