(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Distributed Stable Matching  [mistakes-distributed-stable-matching], prompt 5
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#mistakes-distributed-stable-matching-p5
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

(* Preferences: column j of man is man j's ranking of women (best first).
   Distributions: column j of piMan is man j's probability vector over women. *)
distributedRound[man_, woman_, piMan_, piWoman_, up_: 2, down_: 1/2] :=
 Module[{n = Length[man], rankM, rankW, choice, offers, accepted,
   freeM, freeW, matching, pM, pW, blocking, newM = piMan, newW = piWoman},
  rankM = Table[Ordering[man[[All, m]]], {m, n}];
  rankW = Table[Ordering[woman[[All, w]]], {w, n}];
  (* 1. each man samples a woman from his distribution *)
  choice = Table[RandomChoice[piMan[[All, m]] -> Range[n]], {m, n}];
  (* 2. each woman keeps her most preferred proposer *)
  offers = GroupBy[Transpose[{Range[n], choice}], Last -> First];
  accepted = KeyValueMap[Function[{w, ms}, {First@MinimalBy[ms, rankW[[w, #]] &], w}], offers];
  (* 3. complete to a perfect matching at random *)
  freeM = Complement[Range[n], accepted[[All, 1]]];
  freeW = Complement[Range[n], accepted[[All, 2]]];
  matching = Join[accepted, Transpose[{freeM, RandomSample[freeW]}]];
  pM = Association[Rule @@@ matching];
  pW = Association[Rule @@@ (Reverse /@ matching)];
  (* 4. local stability check: blocking pairs *)
  blocking = Select[Tuples[{Range[n], Range[n]}],
    Function[e, With[{m = e[[1]], w = e[[2]]},
      pM[m] =!= w && rankM[[m, w]] < rankM[[m, pM[m]]] &&
      rankW[[w, m]] < rankW[[w, pW[w]]]]]];
  If[blocking === {}, Return[{piMan, piWoman, matching, True}]];
  (* 5. multiplicative update at the nodes involved in blocking pairs *)
  Do[With[{m = e[[1]], w = e[[2]]},
     newM[[w, m]] *= up;  newM[[pM[m], m]] *= down;
     newW[[m, w]] *= up;  newW[[pW[w], w]] *= down], {e, blocking}];
  newM = Transpose[Normalize[#, Total] & /@ Transpose[newM]];
  newW = Transpose[Normalize[#, Total] & /@ Transpose[newW]];
  {newM, newW, matching, False}
 ]
