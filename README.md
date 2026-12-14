# Anki Voice Review

**Practice active recall while hiking, riding a stationary bike, or taking a break from driving.** Recall what you learned this morning while it’s still fresh, then revisit it over time to build long-term memory.

Pick an Anki deck, put your phone away, and answer out loud. Your voice reviews and screen reviews share one schedule. Open Anki later and it already knows what you practiced.

![Pick a deck, hear a question, answer and rate it aloud. Anki schedules the next review and sends the next card. Anki’s Review Heatmap add-on shows a year of illustrative voice and screen activity.](diagrams/voice.png)

**v1 started December 13, 2026** · [Sample session](#what-it-sounds-like) · [Research](#why-recall-and-spacing-work-together) · [Agent guide](AGENTS.md)

## What it sounds like

> **You**  Start geography.
>
> **Voice**  What’s the capital of Portugal?
>
> **You**  Lisbon. Medium.
>
> **Voice**  Right. What’s the capital of Australia?
>
> **You**  Sydney. Easy.
>
> **Voice**  Wrong. Canberra. Try again or next?

**Accuracy and difficulty are separate.** You decide how hard recall felt. The agent checks your answer against the card, accepting equivalent wording and requiring essential numbers and dates. It waits for your rating, even if you pause.

| What you say | What Anki records |
| --- | --- |
| Right answer + Easy | Easy (4) |
| Right answer + Medium | Good (3) |
| Right answer + Hard | Hard (2) |
| Wrong answer at any difficulty, or “I don’t know” | Again (1) |
| Optional retry after a miss | No second rating |

## How it works

1. **Choose a deck.** A ChatGPT project asks AnkiMCP for voice-ready decks. Anki on the connected Mac supplies the next scheduled card. The connector skips cards that need a picture.
2. **Answer and rate.** The voice agent hears “Lisbon. Medium.” and sends the verdict and difficulty together. It keeps the answer key silent until you respond.
3. **Continue.** Anki records the rating and schedules the card. If you get it right, you hear “Right” and the next question in the same response. After a miss, you can practice once or move on.

## What’s running

**Voice pilot.** We verified all four ratings and the ungraded retry through ChatGPT in text mode. We still need to test a full AirPods session with the phone locked. This repository shares the design and an offline example. The connector and decks stay private.

**Activity dashboard.** We installed [Review Heatmap](https://github.com/glutanimate/review-heatmap) in Anki. Every graded voice review counts toward the same daily total as a screen review. The add-on reads Anki’s review log when the view refreshes. A miss counts once, even if you retry it. The diagram uses sample activity to keep study history private.

## Why recall and spacing work together

| Question | Evidence from meta-analyses |
| --- | --- |
| Why answer before looking? | [Yang et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/33683913/) found that classroom quizzing improved learning on average across 222 studies involving 48,478 students. |
| Why come back later? | [Cepeda et al. (2006)](https://pubmed.ncbi.nlm.nih.gov/16719566/) reviewed 317 experiments. Longer retention goals generally favored longer gaps between practice sessions. |
| Why combine the two? | [Latimier, Peyre & Ramus (2021)](https://link.springer.com/article/10.1007/s10648-020-09572-8) reviewed 29 studies. Spreading recall attempts over time improved later retention compared with practicing them back to back. |

These studies support spaced recall. They did not test this voice interface. Use it where you can safely focus on a question. [Hands-free tasks can still distract drivers.](https://www.nhtsa.gov/book/countermeasures-that-work/distracted-driving)

## Try the rating rules

Run `python3 examples/check.py` from the repository root. It checks seven [sample answers](examples/reviews.json) offline using supplied verdicts. No account, packages, or Anki collection required.

[Diagram source](diagrams/voice.svg) · [Editable flow](diagrams/review.excalidraw)
