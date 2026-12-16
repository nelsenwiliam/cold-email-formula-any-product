#!/usr/bin/env python3
"""Write the cold email formula entry to /output/entry.txt (pure stdlib)."""
import os

ENTRY = """SUBJECT — pick one:
1. [Name], quick idea for [Company]
2. Saw [trigger] at [Company]
3. Still wrestling with [pain]?
4. Cut [pain] in 15 minutes?

Hi [First name],

Saw [Company] [trigger: hiring / launching / expanding / your post on X] — congrats. Teams at that stage usually tell us [pain] starts eating [hours / budget / deals] every week.

We help [similar teams] [outcome] with [Product]: it [plain-English mechanism], without [usual hassle: new tools / long setup / extra headcount]. [Proof if true: "Acme cut reporting from 6 hours to 40 minutes." None? Delete.]

Worth a 15-minute look this week — Tuesday or Thursday morning? I'll show exactly how it'd work for [Company], and you can say no on the call.

[Your name]
[Title], [Product]

FOLLOW-UP (3 business days later, same thread):
Hi [First name] — floating this up in case [pain] is still on your plate. Still open to that 15-minute look Tuesday or Thursday? If timing's wrong, just say so and I'll close the loop.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
