# One Perfect Dish: Beef Rendang

Entry for the make.fun bounty "One Perfect Dish: The Indonesian Recipe
Bounty".

`main.py` writes a single concrete Indonesian recipe — Beef Rendang
(Rendang Sapi) from West Sumatra, serves 4 — to `/output/entry.txt`.
The recipe gives exact amounts in grams and millilitres, a blended
spice paste (bumbu) with its own proportions, timed steps with heat
levels, and clear doneness cues (fork-tender meat, red-brown oil,
thick dark paste clinging to the beef).

Run:

```sh
python3 main.py
```

The program validates the text against the gate (1-1000 characters,
UTF-8, not only whitespace) before writing it, and writes it with no
trailing newline so the character count is preserved.
