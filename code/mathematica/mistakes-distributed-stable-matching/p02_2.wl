(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Distributed Stable Matching  [mistakes-distributed-stable-matching], prompt 2
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#mistakes-distributed-stable-matching-p2
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

man   = {{1, 2}, {2, 1}};   (* man 1: w1 > w2;  man 2: w2 > w1 *)
woman = {{2, 1}, {1, 2}};   (* woman 1: m2 > m1; woman 2: m1 > m2 *)
stableMatchingQ[man, woman, {{1, 1}, {2, 2}}]   (* True: men get their first choices *)
stableMatchingQ[man, woman, {{1, 2}, {2, 1}}]   (* True: women get their first choices *)
