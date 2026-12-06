#!/usr/bin/env python3
"""Write one concrete Indonesian recipe to /output/entry.txt.

The recipe is Beef Rendang (Rendang Sapi) from West Sumatra, written
for a home cook: exact amounts, a blended spice paste (bumbu), timed
steps with heat levels, and clear doneness cues. The program validates
the text against the competition gate (1-1000 characters, UTF-8,
not only whitespace) before writing it, and writes it byte-exact
with no trailing newline so the character count is preserved.
"""

import os
import sys

RECIPE = """Beef Rendang \u2014 West Sumatra, Serves 4

Ingredients: 800g beef chuck, 4cm cubes; 400ml coconut milk; 2 tbsp tamarind water; 2 lemongrass stalks, bruised; 3 kaffir lime leaves; 1 turmeric leaf; 2 tsp salt; 1 tsp palm sugar.

Bumbu, blended smooth: 8 shallots; 4 garlic cloves; 5 dried red chillies, soaked; 3cm each ginger, galangal, turmeric; 1 tsp coriander; 1/2 tsp cumin; 60ml water.

Method: 1. Fry bumbu over medium heat 5 minutes until fragrant and the oil separates. 2. Add beef, lemongrass, leaves and coconut milk; bring to a gentle boil, then low. 3. Simmer uncovered 2 hours, stirring every 15 minutes, until thick and dark brown. 4. Add tamarind water, salt and sugar; cook 30 minutes more on low, stirring often, until the meat is fork-tender, the oil glistens red-brown and only a thick dark paste clings to the beef. Rest 10 minutes; serve with rice.

Meltingly tender beef in a caramelised spice paste \u2014 smoky, coconut-rich and warmly hot, lemongrass bright against the heat."""

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
MAX_CHARS = 1000


def validate(text):
    """Check the gate: 1-1000 characters, UTF-8, not only whitespace."""
    if not text or text.isspace():
        raise ValueError("recipe is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} characters, over the 1000 limit")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return len(text)


def main():
    char_count = validate(RECIPE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(f"Wrote {OUTPUT_PATH}: {char_count} characters, UTF-8, gate OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
