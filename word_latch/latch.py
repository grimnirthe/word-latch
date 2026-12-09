"""Loom's latch in front of the send (Loom, 2026-12-09; Matt approved wiring it on the box).

"Wire it on the box as a latch in front of the send. Not a replacement. The old gate still
has to say send. v3 has to say send. If either one holds, the source stays and the mouth
does not get another try. B stays a column."

Loom's code, verbatim (gate = loom_gate_v3.gate):

    def latch(source, mouthed, sender_says_send):
        decision, why = gate(source, mouthed)
        if decision == "hold" or not sender_says_send:
            return source, "hold", why
        return mouthed, "send", []

On a hold the latch returns the SOURCE. That means the source stays with the sender; it is
NOT delivered to the receiver. The bridge delivers nothing on a hold, as before.

Flag: LATCH_ON below, or the environment variable WORD_LATCH=0 turns the latch off.
With the latch off the bridge behaves exactly as before (old sender-side gate only).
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
