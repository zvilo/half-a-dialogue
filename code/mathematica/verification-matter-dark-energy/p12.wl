(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Matter and Dark Energy  [verification-matter-dark-energy], prompt 12
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#verification-matter-dark-energy-p12
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

L = 4; kappa = 1;
{g2, g3} = WeierstrassInvariants[{L/2, I L/2}];  (* g3 should be 0 *)
{e1, e2, e3} = {Sqrt[g2]/2, 0, -Sqrt[g2]/2};
lam = Sqrt[e1 - e3]; m = (e2 - e3)/(e1 - e3);    (* m = 1/2 *)

(* potential, field and tidal function *)
Phi[x_, y_] := kappa (Log[Abs[WeierstrassSigma[x + I y, {g2, g3}]]] - Pi (x^2 + y^2)/(2 L^2));
field[x_, y_] := With[{w = kappa (WeierstrassZeta[x + I y, {g2, g3}] - Pi (x - I y)/L^2)},
   -{Re[w], -Im[w]}];   (* acceleration = -grad Phi *)
tidal[x_, y_] := -kappa/2 WeierstrassP[x + I y, {g2, g3}];

(* the same wp through Jacobi functions *)
pSN[z_] := e3 + lam^2/JacobiSN[lam z, m]^2;
pSC[z_] := e1 + lam^2/JacobiSC[lam z, m]^2;
pDN[z_] := e2 + lam^2 JacobiDN[lam z, m]^2/JacobiSN[lam z, m]^2;
cdCheck[z_] := (WeierstrassP[z, {g2, g3}] - e1)/(WeierstrassP[z, {g2, g3}] - e2) -
   JacobiCD[lam z, m]^2;
cnCheck[z_] := (WeierstrassP[z, {g2, g3}] - e1) - lam^2 JacobiCN[lam z, m]^2/JacobiSN[lam z, m]^2;

(* consistency checks at a sample point: all should be ~0 *)
z0 = 0.7 + 0.4 I;
Chop[N[{WeierstrassP[z0, {g2, g3}] - pSN[z0], WeierstrassP[z0, {g2, g3}] - pSC[z0],
   WeierstrassP[z0, {g2, g3}] - pDN[z0], cdCheck[z0], cnCheck[z0]}]]

(* periodicity check of the potential: both ~0 *)
Chop[N[{Phi[0.7 + L, 0.4] - Phi[0.7, 0.4], Phi[0.7, 0.4 + L] - Phi[0.7, 0.4]}]]

DensityPlot[Phi[x, y], {x, 0.01, 2 L}, {y, 0.01, 2 L}, PlotPoints -> 60,
  ColorFunction -> "SunsetColors", PlotLegends -> Automatic]
