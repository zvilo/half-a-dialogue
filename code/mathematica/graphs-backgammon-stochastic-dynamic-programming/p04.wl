(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Backgammon and Stochastic Dynamic Programming  [graphs-backgammon-stochastic-dynamic-programming], prompt 4
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-backgammon-stochastic-dynamic-programming-p4
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

ClearAll[singleMoves, twoDice, plays, expVal, toState];

(* all results of playing one die d on the count vector m (m[[p]] = checkers on point p) *)
singleMoves[m_List, d_Integer] := Module[{k = Length[m], hi, res = {}},
  hi = Max[Flatten[Position[m, x_ /; x > 0]], 0];      (* highest occupied point *)
  Do[
    If[m[[p]] > 0,
      Which[
        p - d >= 1, AppendTo[res, ReplacePart[m, {p -> m[[p]] - 1, p - d -> m[[p - d]] + 1}]],
        p - d == 0 || p == hi, AppendTo[res, ReplacePart[m, p -> m[[p]] - 1]]]],
    {p, 1, k}];
  res];

twoDice[m_, x_, y_] := Flatten[singleMoves[#, y] & /@ singleMoves[m, x], 1];

(* reachable final states for the roll {a, b}, with the standard legality rules *)
plays[m_List, {a_Integer, b_Integer}] := Module[{front, nxt, fin, big},
  If[a == b,
    front = {m};
    Do[
      nxt = DeleteDuplicates[Flatten[singleMoves[#, a] & /@ front, 1]];
      If[nxt === {}, Break[]];
      front = nxt,
      {4}];
    front,
    fin = DeleteDuplicates[Join[twoDice[m, a, b], twoDice[m, b, a]]];
    If[fin =!= {}, fin,
      big = singleMoves[m, Max[a, b]];
      If[big =!= {}, big, Replace[singleMoves[m, Min[a, b]], {} -> {m}]]]]];

rolls = Tuples[Range[6], 2];                              (* 36 ordered rolls *)

expVal[m_List] := expVal[m] =
  If[Total[m] == 0, 0,
    1 + Total[(Min[expVal /@ plays[m, #]] &) /@ rolls]/36];

toState[i_, j_] := Module[{m = ConstantArray[0, 6]},
  If[i > 0, m[[i]]++]; If[j > 0, m[[j]]++]; m];

TableForm[Table[N[expVal[toState[i, j]], 6], {i, 0, 6}, {j, 0, 6}],
  TableHeadings -> {Range[0, 6], Range[0, 6]}]
