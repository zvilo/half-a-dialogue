# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Recursion, Programming Languages, and Algorithms  [recursion-recursion-programming-languages-algorithms], prompt 4
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-recursion-programming-languages-algorithms-p4
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

def queens(n, row=0, cols=(), d1=(), d2=()):
    if row == n: return 1
    count = 0
    for c in range(n):
        if c not in cols and row - c not in d1 and row + c not in d2:
            count += queens(n, row + 1, cols + (c,), d1 + (row - c,), d2 + (row + c,))
    return count
# queens(8) == 92
