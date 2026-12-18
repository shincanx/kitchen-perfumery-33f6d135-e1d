import os

ENTRY = (
    "Kitchen Perfumery \u2014 inspired by Black Opium (public notes only), 30g at ~17%. "
    "Concentrate 5.00g: coffee CO2 extract 0.90g, vanilla absolute 1.20g, jasmine absolute 0.60g, "
    "orange blossom absolute 0.40g, pear accord (ethyl decadienoate-based) 0.50g, pink pepper EO 0.30g, "
    "patchouli EO 0.60g, cedarwood EO 0.50g. Sticky absolutes: use 10% pre-dilutions in perfumer's alcohol "
    "and weigh 10x, topping alcohol to 25.00g total. Order: vanilla+patchouli+cedar, then coffee, jasmine, "
    "orange blossom, pear, pink pepper last; add alcohol in thirds, swirl till clear in amber glass. "
    "Seal; macerate cool/dark 2\u20134 weeks, shake daily week 1, then weekly; judge on blotter at weeks 2 and 4, not week-1 sharpness. Too sweet next batch: vanilla -0.20g, cedar +0.20g. "
    "Patch test inner elbow 24h; stop if irritated. Flammable\u2014no flame/heat; avoid eyes, broken skin, "
    "children/pets; never ingest. Check each SDS + IFRA leave-on limit; supplier limits override this sketch."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
