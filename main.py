"""One Perfect Dish: The Indonesian Recipe Bounty (make.fun) — v2.

One text, at most 1000 characters: one concrete Indonesian recipe,
amounts and steps included. Judge-filtered winner (75/100): Rendang
Sapi — full spice paste, timings, heat levels and doneness cues.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)
"""

import os

MAX_CHARS = 1000

TEXT = "RENDANG SAPI (serves 4): 500g beef chuck, cubed. Spice paste: 8 shallots, 5 garlic cloves, 3 red chillies, 2cm ginger, 2cm galangal, 1 tsp turmeric — blend smooth. Heat 2 tbsp oil, fry paste 5 min until fragrant. Add 1 bruised lemongrass stalk, 2 kaffir lime leaves, 1 cinnamon stick, 3 cloves. Add beef, coat well. Pour 400ml coconut milk + 100ml water. Simmer LOW 2.5 hours, stirring every 15 min, until the sauce turns dark, oily and clings to the meat. Season 1 tsp salt, 1 tsp palm sugar. Rest 10 min. Serve with steamed rice. The smell alone — coconut, chilli and slow-cooked beef — pulls everyone to the table."

assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
