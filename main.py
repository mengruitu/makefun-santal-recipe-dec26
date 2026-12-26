import os
from pathlib import Path


ENTRY = """A dry, woody perfume inspired by Santal 33, not a copy.
100 g batch: 80 g perfumer's alcohol + 8 g skin-safe sandalwood concentrate + 5 g cedarwood + 2 g cardamom + 2 g violet-leaf accord + 1 g leather accord + 2 g vetiver. Choose concentrates labeled for fine fragrance.
In clean glass, blend the concentrates, add alcohol, and seal. Macerate cool and dark for 4 weeks, gently swirling weekly. Filter if cloudy; let settle 48 hours.
Alcohol is flammable: keep away from heat or flame. Patch-test the finished diluted perfume on a small area; stop if irritation occurs."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
