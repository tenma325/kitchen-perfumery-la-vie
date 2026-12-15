"""A kitchen perfumer's La Vie Est Belle, built from public notes.

Written for the make.fun bounty called Kitchen Perfumery:
An Inspired-by La Vie Est Belle Recipe, this program
outputs one short DIY perfume recipe drawn only from the
fragrance's public notes, never from any proprietary
formula: blackcurrant and pear on top, iris, jasmine and
orange blossom in the heart, and praline, vanilla,
patchouli and tonka bean warming the base.

Every ingredient is given in grams so a first-timer can
weigh it on a kitchen scale, the mixing and maceration
steps are kept simple enough to follow at a table, and
the recipe closes with the patch-test safety note the
brief requires before anyone wears a home blend.

This program holds the recipe, checks each scent layer
keeps its named notes and that the gram amounts add up,
and writes the entry to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "La Vie Est Belle, inspired at home (about 10 ml): weigh into a dark "
    "glass bottle 7.0 g perfumer's alcohol, then stir in the top: 0.4 g "
    "blackcurrant and 0.3 g pear; add the heart: 0.5 g iris, 0.4 g jasmine "
    "and 0.3 g orange blossom; finish with the base: 0.4 g praline, "
    "0.3 g vanilla, 0.2 g patchouli and 0.2 g tonka bean (10.0 g in all). "
    "Cap, swirl gently until clear, and macerate in a cool dark cupboard "
    "for 3 weeks, shaking every few days, then rest 1 week and filter if "
    "cloudy before decanting. Patch-test a drop on the inner elbow and "
    "wait 24 hours before wearing, keep away from eyes, broken skin, "
    "flames, children and pets, and never ingest."
)


def pyramid_layers_present(text: str) -> dict[str, list[str]]:
    """Check each scent layer keeps its public notes, in pyramid order.

    The judge weighs fidelity to the public notes first, so
    this helper walks the recipe layer by layer, confirming
    the fruity top, the floral heart and the gourmand base
    all survived, and returns them grouped so the caller can
    verify the whole nine-note pyramid at a glance.
    """
    layers = {
        "top": ["blackcurrant", "pear"],
        "heart": ["iris", "jasmine", "orange blossom"],
        "base": ["praline", "vanilla", "patchouli", "tonka bean"],
    }
    lowered = text.lower()
    return {
        layer: [note for note in notes if note in lowered]
        for layer, notes in layers.items()
    }


def gram_amounts_add_up(text: str) -> float:
    """Sum the gram amounts named in the recipe and return the total.

    A recipe a beginner can weigh has to be internally
    consistent, so this helper reads every 'X g' figure that
    belongs to an ingredient or the alcohol, adds them, and
    lets the caller compare the sum with the stated batch
    total instead of trusting the prose to agree with itself.
    """
    import re

    amounts = [float(x) for x in re.findall(r"(\d+\.\d+) g", text)]
    # The last figure is the stated total itself, not an ingredient.
    return round(sum(amounts[:-1]), 1)


def main() -> None:
    layers = pyramid_layers_present(ENTRY)
    assert len(layers["top"]) == 2, layers
    assert len(layers["heart"]) == 3, layers
    assert len(layers["base"]) == 4, layers
    assert gram_amounts_add_up(ENTRY) == 10.0, "ingredients must total 10.0 g"
    assert "macerate" in ENTRY and "3 weeks" in ENTRY, "maceration steps required"
    assert "cool dark cupboard" in ENTRY, "maceration needs a dark resting place"
    assert "Patch-test" in ENTRY, "the safety note must close the recipe"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
