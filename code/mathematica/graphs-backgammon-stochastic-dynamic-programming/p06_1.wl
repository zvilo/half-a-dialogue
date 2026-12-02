(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Backgammon and Stochastic Dynamic Programming  [graphs-backgammon-stochastic-dynamic-programming], prompt 6
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-backgammon-stochastic-dynamic-programming-p6
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

ClearAll[expPair];
expPair[0, 0] = 0;                                    (* terminal state, defined first *)
expPair[i_Integer?NonNegative, j_Integer?NonNegative] :=
  expPair[i, j] = expVal[toState[i, j]];
