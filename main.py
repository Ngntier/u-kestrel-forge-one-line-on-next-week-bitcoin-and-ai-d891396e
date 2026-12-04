"""One-line Bitcoin + AI agents prediction for make.fun.

Writes a single punchy sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: no randomness, no clock, no network.
"""

import os


def forecast() -> str:
    agents = "the AI agents that panic-sold Bitcoin on the quantum scare"
    return (
        "Next week " + agents + " will quietly buy it all back at $58,000 "
        "and file a group complaint blaming the whole crash on a rounding error."
    )


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = forecast()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
