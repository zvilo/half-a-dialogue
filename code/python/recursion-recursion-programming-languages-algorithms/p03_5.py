# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Recursion, Programming Languages, and Algorithms  [recursion-recursion-programming-languages-algorithms], prompt 3
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-recursion-programming-languages-algorithms-p3
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

def dfs(root):
    stack = [root]
    while stack:
        node = stack.pop()
        visit(node)
        stack.extend(reversed(node.children))
