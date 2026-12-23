"""One-line McDonald's-style cheeseburger recipe, at most 160 characters.

Every clause is a fast-food tell, not a gourmet one: the bun is steamed,
the patty is a thin 45g 80/20 disc seared 75 seconds a side at 400F, the
onion is dehydrated onion rehydrated (the actual McDonald's spec), the
sauce is counted in dots, and the foil wrap at the end steam-melts the
American cheese into the bun -- the step home recipes always skip.
"""
import os

TEXT = (
    "Steam bun; sear thin 45g 80/20 patty 75s/side at 400°F, salt+pepper; "
    "American cheese, 2 pickles, 1 tsp rehydrated onion, "
    "5 dots mustard+ketchup; foil-wrap 60s."
)


def main() -> None:
    assert "\n" not in TEXT, "entry must be one line"
    assert 1 <= len(TEXT) <= 160, f"entry outside the 1-160 char gate: {len(TEXT)}"
    for required in ("45g", "80/20", "75s", "400°F", "American cheese",
                     "rehydrated onion", "mustard+ketchup", "foil-wrap 60s"):
        assert required in TEXT, f"missing fast-food tell: {required}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote /output/entry.txt ({len(TEXT)} chars, one line)")


if __name__ == "__main__":
    main()
