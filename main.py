"""Empty desk mug at 3 PM begging for a refill.

Candidate lines invented in this session:
1. It is 3 PM and I am empty. Please refill me before I become office decor.
2. I held coffee this morning; now I hold pens and quiet disappointment.
3. Refill me, or I will keep staring at your inbox like it owes me money.
4. Three o'clock, zero coffee, one mug wondering where the love went.
5. I am not a pen holder, I am a coffee mug in a temporary career crisis.
6. You blinked at that spreadsheet; I blinked back, empty and offended.
7. Fill me up, or the pens move in permanently and start paying rent.
8. It's 3 PM, I'm empty, and your spreadsheet is winning the staring contest.
9. Demoted to pen holder at 3 PM: refill me and restore my dignity.

Why the pen-holder / spreadsheet-blink joke wins: it stacks two specific,
visual desk humiliations instead of a generic thirst plea. "Demoted to pen
holder" gives the mug a wounded career arc anyone with a desk recognises,
"judging your inbox" adds personality, and the spreadsheet blink turns the
human's 3 PM fatigue into the punchline, so the refill request feels earned
and witty rather than merely needy. The 3 PM timestamp and empty state are
stated up front, so the whole premise lands in the first few words.

Revision note: the first draft ("office decor") was too generic and passive.
The sharpened final merges the strongest candidates: it keeps the 3 PM and
empty setup, replaces decor with the more humiliating demotion to pen
holder, adds "judging your inbox" for voice, makes the plea direct with
"Refill me", and ends on the spreadsheet-blink reversal, which flips the
joke onto the tired human. Each clause adds a new image, so no word is
wasted within the character limit.
"""

import os

LINE = "It's 3 PM, I'm empty, demoted to pen holder and judging your inbox. Refill me — you blinked at that spreadsheet like it blinked first."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
