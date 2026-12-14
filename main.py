#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The wave that nobody sent.

A one-sentence late excuse for make.fun: a returned wave, a stranger
who never waved, and the long way round taken purely from shame.
Running this file puts that single sentence into /output/entry.txt.
Nothing here reads input, rolls dice, or touches the network.
"""

import os

EXCUSE = (
    "Sorry I'm late — I waved back at someone who wasn't waving "
    "at me, so I had to take the long way round out of pure embarrassment."
)
DESTINATION = "/output/entry.txt"


def guard(sentence):
    """Keep the joke inside the gate: one line, 160 characters tops."""
    if sentence != sentence.strip() or not sentence:
        raise ValueError("the excuse needs no padding around it")
    if len(sentence) > 160:
        raise ValueError("the excuse outgrew its 160-character gate")
    if "\n" in sentence:
        raise ValueError("one sentence means one line, never two")
    if not sentence.endswith("."):
        raise ValueError("the excuse should land with a full stop")
    return sentence


def deliver(sentence):
    sentence = guard(sentence)
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(sentence)
    return sentence


if __name__ == "__main__":
    print(deliver(EXCUSE))
