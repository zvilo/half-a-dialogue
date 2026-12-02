(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Mathematical Pendulum  [approx-mathematical-pendulum], prompt 11
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#approx-mathematical-pendulum-p11
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

KeplerMotion[a_?Positive, b_?Positive] /; b <= a :=
 Module[{ecc, ecAnom, x, y},
  ecc = Sqrt[1 - (b/a)^2];
  (* eccentric anomaly from Kepler's equation u - ecc Sin[u] == 2 Pi t *)
  ecAnom[t_?NumericQ] := Module[{u},
    u /. FindRoot[u - ecc Sin[u] == 2 Pi t, {u, 2 Pi t + ecc Sin[2 Pi t]}]];
  x[t_?NumericQ] := a (Cos[ecAnom[t]] - ecc);   (* Sun at the origin (focus) *)
  y[t_?NumericQ] := b Sin[ecAnom[t]];
  GraphicsRow[{
    Plot[{x[t], y[t]}, {t, 0, 2},
     PlotLegends -> {"x(t)", "y(t)"}, AxesLabel -> {"t (periods)", None},
     PlotLabel -> "coordinates"],
    ParametricPlot[{x[t], y[t]}, {t, 0, 1}, AspectRatio -> Automatic,
     Epilog -> {Red, PointSize[Large], Point[{0, 0}]},
     PlotLabel -> "orbit (Sun at the focus)"]},
   ImageSize -> 800]]

KeplerMotion[2, 1.2]

(* interactive version *)
Manipulate[KeplerMotion[a, b], {{a, 2}, 0.5, 3}, {{b, 1.2}, 0.1, a}]
