# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Recursion, Programming Languages, and Algorithms  [recursion-recursion-programming-languages-algorithms], prompt 2
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-recursion-programming-languages-algorithms-p2
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

def expr():                 # expr ::= term ("+" term)*
    v = term()
    while peek() == '+':
        next_token(); v += term()
    return v

def term():                 # term ::= factor ("*" factor)*
    v = factor()
    while peek() == '*':
        next_token(); v *= factor()
    return v

def factor():               # factor ::= NUMBER | "(" expr ")"
    if peek() == '(':
        next_token(); v = expr(); expect(')'); return v
    return number()
