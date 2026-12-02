(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Roots of Quadratic Polynomials  [approx-roots-quadratic-polynomials], prompt 16
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#approx-roots-quadratic-polynomials-p16
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

(* arithmetic in Q(t), t^3 = n; elements {a,b,c} = a + b t + c t^2 *)
mulK[n_][{a_, b_, c_}, {d_, e_, f_}] :=
  {a d + n (b f + c e), a e + b d + n c f, a f + b e + c d};

invK[n_][{a_, b_, c_}] :=
  LinearSolve[{{a, n c, n b}, {b, a, n c}, {c, b, a}}, {1, 0, 0}];

floorK[n_][x : {a_, b_, c_}] := Module[{p = 60, v},
  If[b == 0 && c == 0, Return[Floor[a]]];
  v = N[a + b n^(1/3) + c n^(2/3), p];
  While[Floor[v - 10^(-p/3)] =!= Floor[v + 10^(-p/3)],
    p = 2 p; v = N[a + b n^(1/3) + c n^(2/3), p]];
  Floor[v]];

(* one Jacobi-Perron step: returns {{b1, b2}, {x1', x2'}} *)
jpStep[n_][{x1_, x2_}] := Module[{ix1, q, b1, b2},
  ix1 = invK[n][x1];
  q = mulK[n][x2, ix1];
  b1 = floorK[n][q]; b2 = floorK[n][ix1];
  {{b1, b2}, {q - {b1, 0, 0}, ix1 - {b2, 0, 0}}}];

TwoDContinuedFractionPeriod[n_Integer?Positive, m_Integer?Positive] :=
 Module[{x1, x2, seen = <||>, digits = {}, i = 0, res, pre = None, period = {}},
  If[IntegerQ[n^(1/3)], Return["n is a perfect cube"]];
  x1 = {0, 1, 0}; x1 -= {floorK[n][x1], 0, 0};   (* frac(n^(1/3)) *)
  x2 = {0, 0, 1}; x2 -= {floorK[n][x2], 0, 0};   (* frac(n^(2/3)) *)
  While[i < m && ! KeyExistsQ[seen, {x1, x2}] && x1 =!= {0, 0, 0},
    seen[{x1, x2}] = i;
    res = jpStep[n][{x1, x2}];
    AppendTo[digits, res[[1]]];
    {x1, x2} = res[[2]]; i++];
  If[KeyExistsQ[seen, {x1, x2}],
    pre = seen[{x1, x2}]; period = Drop[digits, pre]];
  <|"Digits" -> digits, "PreperiodLength" -> pre, "Period" -> period|>]
