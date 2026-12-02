# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Recursion, Programming Languages, and Algorithms  [recursion-recursion-programming-languages-algorithms], prompt 6
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-recursion-programming-languages-algorithms-p6
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import sympy as sp

def closed_form(coeffs, initial):
    """coeffs = [c1, ..., ck] for a_n = c1 a_{n-1} + ... + ck a_{n-k};
       initial = [a_0, ..., a_{k-1}]"""
    n, r = sp.symbols('n r')
    k = len(coeffs)
    p = r**k - sum(c * r**(k - 1 - i) for i, c in enumerate(coeffs))
    roots = sp.roots(sp.Poly(p, r))          # {root: multiplicity}
    unknowns, terms = [], []
    for root, mult in roots.items():
        for j in range(mult):
            u = sp.Symbol(f'u{len(unknowns)}')
            unknowns.append(u)
            terms.append(u * n**j * root**n)
    general = sum(terms)
    eqs = [sp.Eq(general.subs(n, i), initial[i]) for i in range(k)]
    sol = sp.solve(eqs, unknowns, dict=True)[0]
    return sp.simplify(general.subs(sol))

print(closed_form([1, 1], [0, 1]))      # Binet's formula for Fibonacci
print(closed_form([2, -1], [0, 1]))     # a_n = 2a_{n-1} - a_{n-2}: gives n
