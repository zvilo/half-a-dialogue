(* Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
   Dialogue: Fractional Derivatives  [verification-fractional-derivatives], prompt 9
   Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#verification-fractional-derivatives-p9
   Status: NOT RUN: no Wolfram Language engine was available.
   Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue. *)

(* Riemann-Liouville fractional derivative of x^beta, base point 0 *)
fracDPower[alpha_?NonNegative, beta_ /; beta > -1, x_] :=
  Gamma[beta + 1] * (1/Gamma[beta + 1 - alpha]) * x^(beta - alpha)

(* Checks *)
fracDPower[1, 3, x]          (* 3 x^2 *)
fracDPower[1/2, 1, x]        (* 2 Sqrt[x]/Sqrt[Pi] *)
fracDPower[1/2, 1/2, x]      (* Sqrt[Pi]/2 *)
Simplify[fracDPower[1/2, 1/2, x] /. x -> 1]
(* applying 1/2 twice to x gives 1 *)
fracDPower[1/2, 1/2, x] * 2/Sqrt[Pi]   (* = D^(1/2) of (2/Sqrt[Pi]) x^(1/2) = 1 *)
