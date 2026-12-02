# Half a Dialogue: The Art of Learning with AI

Companion repository for the book *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker.

The book prints the learner's half of each conversation: the prompts. This repository holds the other half.
For every prompt block in the book (113 dialogues, 1,219 prompts) there is a full conversation: the prompts as
printed and a reply to each. The replies were generated with Claude Opus 5.5 in December 2026; they are companion
dialogues written for the book, not transcripts of the author's original conversations.

## Contents

| folder | what it is |
|---|---|
| [`dialogues/`](dialogues/) | the 113 dialogues as Markdown files, readable directly on GitHub |
| [`docs/`](docs/) | the same dialogues as a small website (contents, filter, reader, rendered math) |
| [`code/`](code/) | every code block from the dialogues as a separate file, with its status (see [`code/README.md`](code/README.md)) |

Each dialogue is named by its slug, for example `solar-civil-calendar` for "The Civil Calendar" in Chapter 19.
The book's "Full dialogue with Claude" box at the end of each prompt section gives the slug.

## Reading the dialogues online

The website in `docs/` can be served by GitHub Pages: **Settings → Pages → Build and deployment → Deploy from a
branch → `main`, folder `/docs` → Save.** After a minute it is at

    https://zvilo.github.io/half-a-dialogue/

and a single dialogue at `https://zvilo.github.io/half-a-dialogue/#<slug>` (a single turn: `#<slug>-p<n>`).
To make the links and QR codes in the book point here, set `\dialoguebase` in the book's `main.tex` to that address
and recompile.

## Status of the code

- **Python:** run; the printed outputs in the dialogues come from those runs.
- **Lean 4:** not compiled. **Mathematica:** not run. Both are listed in `code/README.md`.

## References

The references for each prompt are printed in the book, at the end of the prompt.
