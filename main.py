"""Write the real-life error message to /output/entry.txt.

Candidates considered, each one sentence of at most 25 words:

1. Error 404: motivation not found, retry after coffee.
2. ERR_MEMORY_LEAK: you entered this room for a reason that has
   been garbage-collected.
3. Error 503: social battery unavailable, retry after 48 hours
   of nobody talking to you.
4. ERR_TOO_MANY_TABS: brain has 47 thoughts open, none is the
   password.
5. WARN_ADULTING_403: fridge holds condiments only, dinner is
   downgraded to toast.
6. Error 0x80070005: access denied, the cat asleep on your
   keyboard outranks you.
7. Error 418: teapot empty of tea, milk and will to host.
8. ERR_SOCK_INDEPENDENCE: one sock has left the pair.

The winner's code does double duty: 0x1F9E6 looks like a deadpan
hex system code, and it is also the Unicode code point of the sock
emoji, so the code itself is quietly about the problem. The lost
sock is the most universal laundry mystery there is, and framing
it as a permanent departure gives the sentence its late punchline.
"""

import os

LINE = (
    "Error 0x1F9E6 (ERR_SOCK_INDEPENDENCE): wash cycle complete, "
    "but one sock has left the pair permanently."
)


def main():
    assert 1 <= len(LINE) <= 180
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
