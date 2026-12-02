# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Recursion, Programming Languages, and Algorithms  [recursion-recursion-programming-languages-algorithms], prompt 4
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-recursion-programming-languages-algorithms-p4
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

def quicksort(a):
    if len(a) <= 1: return a
    p = a[len(a) // 2]
    return (quicksort([x for x in a if x < p]) + [x for x in a if x == p]
            + quicksort([x for x in a if x > p]))
