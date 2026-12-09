# Half a Dialogue: The Art of Learning with AI

Companion repository for the book *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker.

The book prints the learner's half of each conversation: the prompts. This repository holds the other half.
For every prompt block in the book (116 dialogues, 1,294 prompts) there is a full conversation: the prompts as
printed and a reply to each. The replies were generated with Claude Opus 5.5 in December 2026; they are companion
dialogues written for the book, not transcripts of the author's original conversations. One exception:
[`architecture-convex-hull`](dialogues/architecture-convex-hull.md) (Section 11.5, "Can the LLM Escape the Convex
Hull?") is the author's own conversation with ChatGPT, held in Hebrew and translated into English.

## Contents

| folder | what it is |
|---|---|
| [`dialogues/`](dialogues/) | the 116 dialogues as Markdown files, readable directly on GitHub, with their figures in `dialogues/fig/` |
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

## Figures

The dialogues contain 208 figures (SVG, and one PNG from the author's conversation), at least one per dialogue, placed after the reply they illustrate.
They were drawn for this library in Python with matplotlib. Three kinds:

- **computed:** plots made by running the models and programs of the dialogues (for example the bear-off dynamic
  program, the Roche limits, the solstice dates, the Wright–Fisher simulation, the ray-traced black hole);
- **quoted:** charts of numbers that the replies quote from the literature (for example crustal thicknesses or
  meteoritic influx), with the same caveats as the replies;
- **schematic:** explanatory diagrams (the learning simplex, Bloom's taxonomy, geometry sketches), which are not
  drawn to scale and carry no data.

Each caption says which it is when it matters.

## Status of the code

- **Python:** run; the printed outputs in the dialogues come from those runs.
- **Lean 4:** not compiled. **Mathematica:** not run. Both are listed in `code/README.md`.

## References

The references for each prompt are printed in the book, at the end of the prompt.
