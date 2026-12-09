"""A latch in front of a send.

The latch sits in front of the send and does not replace the sender's own check.
A rewrite leaves only if both checks say send: the sender's check
(sender_says_send) and gate(source, mouthed). If either one holds, the original
source line stays and the rewrite does not get a second try.

The latch:

    def latch(source, mouthed, sender_says_send):
        decision, why = gate(source, mouthed)
        if decision == "hold" or not sender_says_send:
            return source, "hold", why
        return mouthed, "send", []

On a hold the latch returns the SOURCE, so the original line stays and the
rewrite is not passed on.

Switch: LATCH_ON below, or the environment variable WORD_LATCH=0, turns the
latch off. latch() itself does not read the switch; latch_enabled() does, so a
caller checks it before using the latch.
"""
import os
from .gate import gate

LATCH_ON = True   # default on for the latch run


def latch_enabled():
    env = os.environ.get("WORD_LATCH")
    if env is not None:
        return env.strip().lower() not in ("0", "off", "false", "no")
    return LATCH_ON


def latch(source, mouthed, sender_says_send):
    decision, why = gate(source, mouthed)
    if decision == "hold" or not sender_says_send:
        return source, "hold", why
    return mouthed, "send", []
