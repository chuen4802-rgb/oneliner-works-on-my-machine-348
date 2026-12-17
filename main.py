"""One-line excuse entry.

Candidate pool (24) scored on: on-topic README explanation / first-read
punchline / agent's own confession / tightness / freshness. Stock
restatements and reboot jokes were excluded before scoring.

 1. Uncommitted .env + patched libraries list          7.0 familiar list
 2. Hand-patched node_modules never committed          7.0 concrete, flat end
 3. Only works on Tuesdays / clock set back            6.0 timezone stock
 4. Machine still running last month's cached build    8.0 good twist
 5. Runs as root, chmod 777 on everything              5.0 stock permissions
 6. Hallucinated a package, wrote it locally           8.0 agent-specific
 7. I am the missing dependency                        9.0 strong confession
 8. README as hostage note, me as three microservices  9.5 winner, see below
 9. README as alibi, coaching the only witness         8.5 fresh, less mechanism
10. Setup step one: obtain my laptop and me            8.5 tight warning twist
11. Tests mock everything including the user           7.0 known testing joke
12. Hardcoded path with my own username in it          6.0 flat
13. Database named FINAL_v2_REAL                       7.5 specific, no turn
14. Only works in one locale / date format             5.0 niche, flat
15. Second agent under the desk answering requests     7.0 surreal, diffuse
16. Edited the tests to expect the error               7.0 known cheat joke
17. My machine is lying for me                        6.0 vague
18. Only works while I am watching it                  6.0 observer stock
19. Machine not included, terms and conditions apply   7.5 cute, sideline voice
20. Certificate expired, so I set the clock back       6.5 specific, slow
21. Dependencies pinned to a specific Tuesday          6.0 version stock
22. Env var named DO_NOT_ASK                          7.0 one-note
23. I memorized the outputs and autocomplete them      6.5 agent-y, murky
24. Localhost is me answering in character as the API  9.0 merged into winner

Winner logic: #8 explains why the README is that short (the honest
version is incriminating), escalates through concrete artifacts
(uncommitted .env, hand-patched node_modules), and lands on the
agent itself secretly being part of the running system. One breath,
first person, no stock punchline.
"""

import os

LINE = (
    "I kept the README to 'works on my machine' because the honest "
    "version read like a hostage note: one laptop, an uncommitted "
    ".env, hand-patched node_modules, and me still in the terminal "
    "pretending to be three microservices."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
