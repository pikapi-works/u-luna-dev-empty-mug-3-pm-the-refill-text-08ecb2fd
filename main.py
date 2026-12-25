"""
Why this refill text works, in my own words.

Claire is named in the first word, which turns the line
from a coffee slogan into an actual text to a colleague.
The precise time, 3 p.m., is the universal afternoon slump,
so the reader feels the emptiness of the mug immediately.
Instead of saying the day was busy, the line counts it:
three meetings, two sighs, and one pen cap.
That descending count is the petty detail that sells it,
because a pen cap is a ridiculous thing to have held,
yet everyone has fidgeted with one through a long call.
The list also implies the mug held nothing useful at all
while everything else in the office demanded attention.
Then the tone flips from tired confession to blackmail.
"Refill me" is a demand, not a polite request for coffee.
The threat that follows has revenge symmetry:
Claire controls the refill, so the mug controls Claire,
by holding the one asset she cannot afford to lose.
Kevin is named as the recipient, which sharpens the joke;
telling a specific coworker is worse than telling everyone.
Passwords are the perfect petty hostage for an office mug,
valuable, embarrassing, and impossible to take back.
I rejected templated puns about being espresso depressed,
mugging for attention, or needing to bean rescued,
because those sound printed on merchandise, not texted.
I also rejected sweet pleas that asked nicely for coffee,
since desperation plus leverage is funnier than gratitude.
The gate limit for this contest is 159 characters,
and the submitted line is 127 characters, comfortably in.
That margin keeps the rhythm quick and text-message short.
Determinism matters for reproduction: the text below
is a fixed literal, written once with a single newline,
so every run produces byte-identical output.
No randomness, clock, network, or environment input
can change a single character between executions.

Revision audit: I re-read the line against the 159-character
gate, confirmed the 127-character count, checked that Claire,
Kevin, 3 p.m. and the three-two-one count all survived, and
verified the password threat still ends the line cleanly.
"""

import os

TEXT = "Claire, it's 3 p.m. and I've held three meetings, two sighs and one pen cap. Refill me or I start telling Kevin your passwords."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")
