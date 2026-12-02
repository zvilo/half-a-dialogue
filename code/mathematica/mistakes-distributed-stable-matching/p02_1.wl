(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Distributed Stable Matching  [mistakes-distributed-stable-matching], prompt 2
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#mistakes-distributed-stable-matching-p2
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

(* man[[k, j]]   = the k-th most preferred woman of man j
   woman[[k, j]] = the k-th most preferred man of woman j
   matching      = list of edges {m, w}                     *)
stableMatchingQ[man_?MatrixQ, woman_?MatrixQ, matching_List] :=
 Module[{n = Length[man], rankM, rankW, pM, pW, rM, rW, blocking},
  (* rankM[[m, w]] = position of woman w in man m's list (1 = best) *)
  rankM = Table[Ordering[man[[All, m]]], {m, n}];
  rankW = Table[Ordering[woman[[All, w]]], {w, n}];
  pM = Association[Rule @@@ matching];               (* man   -> woman *)
  pW = Association[Rule @@@ (Reverse /@ matching)];  (* woman -> man   *)
  (* rank of the current partner; an unmatched person ranks it as n + 1 *)
  rM[m_] := With[{w = Lookup[pM, m, None]}, If[w === None, n + 1, rankM[[m, w]]]];
  rW[w_] := With[{m = Lookup[pW, w, None]}, If[m === None, n + 1, rankW[[w, m]]]];
  blocking = Select[Tuples[{Range[n], Range[n]}],
    Function[e, With[{m = e[[1]], w = e[[2]]},
      Lookup[pM, m, None] =!= w &&
      rankM[[m, w]] < rM[m] &&      (* m prefers w to his partner *)
      rankW[[w, m]] < rW[w]]]];     (* w prefers m to her partner *)
  If[blocking === {}, True, {False, blocking}]
 ]
