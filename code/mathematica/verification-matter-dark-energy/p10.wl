(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Matter and Dark Energy  [verification-matter-dark-energy], prompt 10
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#verification-matter-dark-energy-p10
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

k = 4; eps = 0.1;
{g2, g3} = WeierstrassInvariants[{k/2, I k/2}];
hExact[x_?NumericQ, y_?NumericQ] :=
  Log[Abs[WeierstrassSigma[x + I y, {g2, g3}]]] - Pi (x^2 + y^2)/(2 k^2);
hc = hExact[k/2, k/2];

(* table on one cell, avoiding the singular corner, then periodic interpolation *)
d = k/80;
data = Table[{x, y, 1 - eps (Max[hExact[x, y], -12] - hc)},
   {x, 0, k, d}, {y, 0, k, d}];
nI = Interpolation[Flatten[data, 1], PeriodicInterpolation -> True];

ray[{x0_, y0_}, th_, smax_] := NDSolveValue[{
    x'[s] == Cos[t[s]], y'[s] == Sin[t[s]],
    t'[s] == (-Derivative[1, 0][nI][x[s], y[s]] Sin[t[s]] +
               Derivative[0, 1][nI][x[s], y[s]] Cos[t[s]])/nI[x[s], y[s]],
    x[0] == x0, y[0] == y0, t[0] == th},
   {x, y}, {s, 0, smax}];

(* closest approach of the ray to q *)
miss[p_, q_, th_?NumericQ] := Module[{sol, L0 = 1.5 Norm[q - p]},
   sol = ray[p, th, L0];
   NMinValue[{Norm[{sol[[1]][s], sol[[2]][s]} - q], 0 <= s <= L0}, s]];

geodesicShoot[p_, q_ : {0.3, 0.3}] := Module[{th0, th, L0 = 1.5 Norm[q - p], sol, sStar},
   th0 = ArcTan @@ (q - p);
   th = th /. Last@FindMinimum[miss[p, q, th], {th, th0, th0 + 0.05}];
   sol = ray[p, th, L0];
   sStar = s /. Last@NMinimize[{Norm[{sol[[1]][s], sol[[2]][s]} - q], 0 <= s <= L0}, s];
   Table[{sol[[1]][s], sol[[2]][s]}, {s, 0, sStar, sStar/200}]];
