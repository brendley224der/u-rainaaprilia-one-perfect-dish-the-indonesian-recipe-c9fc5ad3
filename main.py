#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete Indonesian recipe to /output/entry.txt.
Pure standard library only; output is fixed text, byte-identical on
every run.
"""

import os

RECIPE = """RENDANG DAGING SAPI (Sumatera Barat) — Serves 4
Slow-braised beef in spiced coconut milk until the sauce turns dark and oily and the meat falls apart at a touch.

Ingredients: 500 g beef chuck, cubed 4 cm; 400 ml coconut milk; 2 stalks lemongrass, bruised; 3 kaffir lime leaves; 1 turmeric leaf (or bay leaf); 2 tbsp oil; 1 tsp salt; 1 tsp palm sugar.
Spice paste: 8 shallots; 4 garlic cloves; 5 dried red chillies, soaked; 3 cm ginger; 3 cm galangal; 3 cm turmeric; 1 tsp coriander seeds.

Steps: 1. Blend the paste smooth. 2. Fry it in oil over medium heat, 5 min, until fragrant and darkened. 3. Add the beef, lemongrass and leaves; stir 3 min to coat. 4. Pour in the coconut milk, salt and palm sugar; bring to a gentle boil. 5. Simmer on low, lid ajar, 2.5–3 hours, stirring every 15 min, until the sauce is thick, dark brown and the oil separates. 6. Rest 10 min. Serve with steamed rice; leftovers keep 3 days chilled and taste even better the next day."""

OUTPUT = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
