-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Recursion, Programming Languages, and Algorithms  [recursion-recursion-programming-languages-algorithms], prompt 1
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-recursion-programming-languages-algorithms-p1
-- Status: Not run.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Data.Function (fix)
factorial = fix (\f n -> if n == 0 then 1 else n * f (n - 1))
