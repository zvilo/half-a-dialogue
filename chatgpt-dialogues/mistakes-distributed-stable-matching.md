# Distributed Stable Matching

*Critical Thinking and AI Mistakes · Dialogue 29 of 113*

**Learner:** What makes an assignment stable?

**ChatGPT:** A matching is stable if no unmatched pair prefers each other to their assigned partners. With strict complete preferences on both sides, deferred acceptance returns a stable matching.

**Learner:** What changes in a distributed version?

**ChatGPT:** Each proposer sends to one candidate at a time. Receivers keep their best proposal so far and reject weaker ones. Version or sequence messages so a stale rejection cannot undo a later state, and account for message cost separately from round complexity.

[All ChatGPT dialogues](README.md)
