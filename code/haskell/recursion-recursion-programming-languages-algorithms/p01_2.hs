-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Recursion, Programming Languages, and Algorithms  [recursion-recursion-programming-languages-algorithms], prompt 1
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-recursion-programming-languages-algorithms-p1
-- Status: Not run.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- structural recursion on lists via pattern matching
myLength :: [a] -> Int
myLength []     = 0
myLength (_:xs) = 1 + myLength xs

-- recursion schemes: foldr captures the common pattern
mySum :: [Integer] -> Integer
mySum = foldr (+) 0
