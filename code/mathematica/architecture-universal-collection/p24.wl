(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: The Universal Collection  [architecture-universal-collection], prompt 24
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#architecture-universal-collection-p24
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

n = 5;
Graphics3D[{Sphere[#, 0.3] & /@ Select[Tuples[Range[0, n - 1], 3], Total[#] <= n - 1 &]}]
