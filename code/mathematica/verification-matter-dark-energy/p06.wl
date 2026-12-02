(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Matter and Dark Energy  [verification-matter-dark-energy], prompt 6
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#verification-matter-dark-energy-p6
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

k = 4;            (* lattice spacing: masses at (i k, j k) *)
eps = 0.1;        (* strength 2 kappa / c^2, exaggerated so bending is visible *)
R = 3;            (* include masses with |i|, |j| <= R *)
masses = Flatten[Table[{i k, j k}, {i, -R, R}, {j, -R, R}], 1];

(* logarithmic 2D potential, truncated sum *)
phi[x_?NumericQ, y_?NumericQ] := Total[Log[Norm[{x, y} - #]] & /@ masses];
phiC = phi[k/2, k/2];
nIndex[x_?NumericQ, y_?NumericQ] := 1 - eps (phi[x, y] - phiC);

geodesic[p_, q_ : {0.3, 0.3}, m_ : 25] := Module[{vars, pts, len, init, sol},
  vars = Table[{a[i], b[i]}, {i, m - 1}];
  pts = Join[{p}, vars, {q}];
  len = Sum[With[{mid = (pts[[i]] + pts[[i + 1]])/2},
      nIndex[mid[[1]], mid[[2]]] Norm[pts[[i + 1]] - pts[[i]]]], {i, m}];
  init = Flatten[Table[{{a[i], p[[1]] + i (q[[1]] - p[[1]])/m},
                        {b[i], p[[2]] + i (q[[2]] - p[[2]])/m}}, {i, m - 1}], 1];
  sol = Last@FindMinimum[len, init];
  Join[{p}, vars /. sol, {q}]
 ]

path = geodesic[{1.5, 1.5}];
Show[ListLinePlot[path, PlotStyle -> Thick],
     Graphics[{Red, PointSize[Large], Point[Select[masses, Norm[#] < 2 k &]]}],
     AspectRatio -> 1, PlotRange -> {{-1, 2 k}, {-1, 2 k}}]
