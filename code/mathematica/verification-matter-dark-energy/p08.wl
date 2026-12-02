(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Matter and Dark Energy  [verification-matter-dark-energy], prompt 8
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#verification-matter-dark-energy-p8
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

opticalLength[pts_] := Total[Table[With[{mid = (pts[[i]] + pts[[i + 1]])/2},
     nIndex @@ mid Norm[pts[[i + 1]] - pts[[i]]]], {i, Length[pts] - 1}]];
straight = Table[{1.5, 1.5} + t ({0.3, 0.3} - {1.5, 1.5}), {t, 0, 1, 1/25}];
{opticalLength[path], opticalLength[straight]}
