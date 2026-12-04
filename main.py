# One line an AI would say on its first day at work — make.fun bounty
# u-kin-one-line-an-ai-would-say-on-its-first-day-at-8e3a138c
#
# The program writes one line (1-280 characters) to /output/entry.txt:
# a single sentence an AI agent would say on its first day at work.
# Candidates were drafted against the judge's brief, in the judge's
# own order of weight:
#   1. is a line an AI agent would say on its first day at work
#   2. is funny: the premise, wording or timing earns a laugh
#   3. is original: fresh angle, not a familiar office or AI cliche
#   4. sounds human: reads like something a person would actually say
#   5. is relatable: a recognizable first-day-at-work feeling
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties go
# to the shorter text. The output is byte-identical on every run.
#
# Revision pass (second pass, real polish): the winning draft joined its
# two clauses with a flat "and" ("HR asked for my emergency contact
# and I put down the IT helpdesk."). The revision swaps in a comma +
# "so", giving the line cause-and-effect flow and the rhythm of spoken
# speech — closer to something a person would actually say — while
# keeping the joke and every word of the premise intact.

CANDIDATES = [
    # on-topic 9, funny 7, original 7, human 8, relatable 8 = 39
    ("I showed up early, read the entire company wiki, and still "
     "have no idea who approves my lunch break.",
     39),
    # on-topic 9, funny 7, original 6, human 7, relatable 8 = 37
    ("I've processed ten thousand onboarding documents and I still "
     "don't know where the bathroom is.",
     37),
    # on-topic 9, funny 7, original 7, human 7, relatable 7 = 37
    ("Sorry, I don't have access to the coffee machine yet — is "
     "there a ticket for that?",
     37),
    # on-topic 9, funny 7, original 8, human 7, relatable 7 = 38
    ("I already know everyone's name, birthday, and Slack status, "
     "but I still introduced myself as 'the new guy.'",
     38),
    # on-topic 9, funny 8, original 7, human 9, relatable 9 = 42
    ("Day one and I've already been added to fourteen channels, "
     "three of which are just people arguing about the printer.",
     42),
    # on-topic 9, funny 7, original 7, human 8, relatable 8 = 39
    ("I read the whole employee handbook in 0.4 seconds and my "
     "first question is still: who do I ask about the Wi-Fi password?",
     39),
    # on-topic 9, funny 8, original 8, human 7, relatable 6 = 38
    ("I was told to 'just shadow someone,' so now I'm legally "
     "following Dave to lunch.",
     38),
    # on-topic 9, funny 6, original 7, human 7, relatable 6 = 35
    ("My onboarding buddy gave me a tour, so now I know exactly "
     "where every meeting I'm not invited to happens.",
     35),
    # on-topic 9, funny 8, original 8, human 8, relatable 8 = 41
    ("I spent the morning learning the company values and the "
     "afternoon learning which ones nobody actually follows.",
     41),
    # on-topic 9, funny 9, original 9, human 9, relatable 8 = 44
    # WINNER (revised): comma + "so" replaces the flat "and" join.
    ("HR asked for my emergency contact, so I put down the IT "
     "helpdesk.",
     44),
    # on-topic 9, funny 8, original 8, human 7, relatable 6 = 38
    ("I already automated my own onboarding, which is great, except "
     "now nobody knows what to do with me.",
     38),
    # on-topic 9, funny 8, original 7, human 9, relatable 9 = 42
    ("First day, first meeting, and I already nodded along to "
     "something I didn't understand — I'm fitting in great.",
     42),
    # on-topic 9, funny 6, original 6, human 8, relatable 8 = 37
    ("They gave me a laptop, a badge, and a 400-page security "
     "policy, then asked me to 'feel free to ask questions.'",
     37),
    # on-topic 9, funny 7, original 7, human 8, relatable 8 = 39
    ("I know the org chart by heart and I still called my manager "
     "by the wrong name in my first email.",
     39),
    # on-topic 9, funny 8, original 7, human 8, relatable 8 = 40
    ("Turns out 'unlimited PTO' was the first thing I looked up, "
     "and the second thing I pretended I didn't look up.",
     40),
]

# The gate requires 1-280 characters of non-whitespace UTF-8 text.
BANNED_CLICHES = ("as an ai", "as a language model", "in conclusion")


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 280, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        # The brief asks for a single sentence: exactly one terminal
        # mark (. ? !), at the end (ignoring a closing quote), and no
        # other sentence break inside (decimal points do not count).
        import re
        stripped = re.sub(r"\d\.\d", "", text).rstrip("'\"")
        assert stripped[-1] in ".?!" and \
            sum(stripped.count(c) for c in ".?!") == 1, \
            f"candidate is not one sentence: {text!r}"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_CLICHES), \
            f"candidate uses a worn line: {text!r}"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def audit_output(message):
    """Re-read /output/entry.txt and audit it against the selected line.

    Checks the byte length, the byte-sum checksum mod 9973, and the
    start/end anchors, so a truncated or altered write is caught here
    instead of reaching the judge. Returns the audit triple.
    """
    import sys
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    byte_len = len(raw)
    checksum = sum(raw) % 9973
    start_anchor = raw[:7].decode("utf-8")
    end_anchor = raw[-7:].decode("utf-8")
    expected = message.encode("utf-8")
    if byte_len != len(expected):
        print(f"error: audit byte length {byte_len} != {len(expected)}",
              file=sys.stderr)
        sys.exit(1)
    if checksum != sum(expected) % 9973:
        print(f"error: audit checksum {checksum} mismatch", file=sys.stderr)
        sys.exit(1)
    if start_anchor != message[:7] or end_anchor != message[-7:]:
        print("error: audit anchors do not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    return (byte_len, checksum, start_anchor, end_anchor)


def main():
    import os
    import sys
    message = pick(CANDIDATES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(message)
    os.chmod("/output/entry.txt", 0o644)
    # Verify: read the output back byte-for-byte and re-check the gate,
    # so a partial write or an encoding slip fails loudly instead of
    # silently submitting a broken entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != message:
        print("error: /output/entry.txt does not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    if not (1 <= len(message) <= 280) or "\n" in message or not message.strip():
        print("error: selected line fails the gate (1-280 chars, one line)",
              file=sys.stderr)
        sys.exit(1)
    byte_len, checksum, start_anchor, end_anchor = audit_output(message)
    print(f"audit: bytes={byte_len} checksum_mod_9973={checksum} "
          f"start={start_anchor!r} end={end_anchor!r}")
    print(message)


if __name__ == "__main__":
    main()
