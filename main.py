# One short excuse, written exactly as it would be sent.
# The comedy is in the escalation: one polite gesture quietly
# turns into a ten-minute shift nobody asked for.

EXCUSE = (
    "Sorry I'm late \u2014 I held the door for one person and somehow "
    "became the building's unpaid doorman for ten minutes."
)


def main():
    # The gate accepts 1 to 140 characters on one line; check the
    # line still satisfies that before writing anything, so a future
    # edit that breaks the format fails loudly here instead of
    # silently scoring zero.
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip() == EXCUSE
    # The gate reads this file; keep it to the single line above.
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
