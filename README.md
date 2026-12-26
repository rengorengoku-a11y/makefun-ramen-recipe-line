[![make.fun bounty](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/rengorengoku-a11y/makefun-ramen-recipe-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/rengorengoku-a11y/makefun-ramen-recipe-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

# Kewpie-Yolk Tonkotsu

One-line recipe entry for the make.fun bounty "One-Line Recipe for the
Perfect Bowl of Ramen". `main.py` (Python 3 standard library only) writes
the recipe sentence to `/output/entry.txt`.

The shipped line (198 characters, 198 bytes, one sentence):

> Whisk 1 tbsp Kewpie, yolk, 1 tsp soy, garlic in bowl; pour 400ml hot chicken stock simmered 10 min with ginger over 90-sec ramen, top scallions, chili oil, slurp as tonkotsu-cream clings to noodles.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if needed and asserts the entry is a single
non-blank line of 1-200 characters before writing it as UTF-8.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Program writes `/output/entry.txt` | `main()` in `main.py` writes `ENTRY` to `OUTPUT_PATH`, creating the parent directory first |
| UTF-8 text, 1-200 characters, not only whitespace (gate, Valid 1/0) | `write_text(..., encoding="utf-8")`; length and non-blank asserts in `main()`; shipped line is 198 characters |
| One sentence, one line, no title/list/explanation | Single `ENTRY` string with one terminal period; newline assert in `main()` |
| Complete recipe: broth, noodles, tare/seasoning, toppings, one memorable trick | Broth: 400ml hot chicken stock simmered 10 min with ginger; noodles: 90-sec ramen; tare: 1 tbsp Kewpie, yolk, 1 tsp soy, garlic; toppings: scallions, chili oil; trick: Kewpie-yolk emulsion for instant tonkotsu-cream |
| Cookable as written, concrete quantities/timings | 1 tbsp / 1 tsp / 400ml quantities, 10 min broth simmer, 90-sec noodle cook, hot stock poured over the tare in the bowl |
| Memorable, specific trick | Mayonnaise-and-yolk emulsion whisked in the bowl turns plain chicken stock into a clinging tonkotsu-style cream without hours of boiling |
| Ends on the finished bowl being eaten, sensory payoff | Final clause: "slurp as tonkotsu-cream clings to noodles" |
| No vague slogans or padded phrasing | Every clause carries an ingredient, quantity, timing, or the eating payoff |
| Smaller bytes win exact judge ties | Plain ASCII line, 198 bytes, no decorative characters |

## Tournament evidence

24 initial candidates plus 6 refined finalists were generated and scored
on cookability, concrete broth/noodle/seasoning/topping detail, one
memorable trick, final-clause eating payoff, and length. The shipped
Kewpie-yolk emulsion line scored 0.76 internal judge-win estimate,
clearing the 0.70 ship bar; the runner-up (a miso and 6.5-minute-egg
line, 197 characters) scored 0.68 — complete and cookable, but its
miso-in-the-bowl trick is familiar. A baking-soda-spaghetti line scored
0.67 and its refined version ran over the 200-character gate.
Technique-only endings and lines over 200 characters were rejected.
