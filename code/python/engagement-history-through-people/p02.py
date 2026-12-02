# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: History Through People  [engagement-history-through-people], prompt 2
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#engagement-history-through-people-p2
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)
