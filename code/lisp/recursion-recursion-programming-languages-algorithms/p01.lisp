;; Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
;; Dialogue: Recursion, Programming Languages, and Algorithms  [recursion-recursion-programming-languages-algorithms], prompt 1
;; Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-recursion-programming-languages-algorithms-p1
;; Status: Not run.
;; Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

(defun factorial (n)
  (if (= n 0)
      1
      (* n (factorial (- n 1)))))

(defun my-length (lst)
  (if (null lst)
      0
      (+ 1 (my-length (cdr lst)))))
