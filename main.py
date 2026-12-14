import os

ENTRY = """AUDIT: 7 locked (frame/angle/lens/light/backdrop/shadow/style) + 1 swap + 3 trap fixes = 11, 0 guessed.
FORMULA: Studio e-commerce photo of [SWAP: product+material+size], hero fills 82% of 1:1 frame, camera 38° above front-left, 90mm f/7.1 tack-sharp, 120x80cm softbox 47° left, 5500K, fill card right at 38%, seamless #F4F1EA, contact shadow 18% falling right, label square-on, true colour, undistorted; no hands/props/room reflections.
TRAPS: glossy: feather key 15° off label. dark: backdrop #E8E2D4, +0.7 stop. clear: black edge cards, 22% backlight.
EXAMPLE: Amber glass serum bottle, 30ml, fills 82% of 1:1 frame, 38° above front-left, 90mm f/7.1, softbox 47° left 5500K, fill 38%, #F4F1EA seamless, 18% shadow right, label square-on, true colour, no hands/props."""


def validate_length(text):
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    return True


def validate_structure(text):
    # Audit arithmetic must add up: 7 locked + 1 swap + 3 traps = 11.
    assert "7 locked" in text and "+ 1 swap + 3 trap fixes = 11" in text
    for trap in ("glossy:", "dark:", "clear:"):
        assert trap in text, trap
    assert text.count("[SWAP:") == 1
    assert "EXAMPLE:" in text and "82%" in text.split("EXAMPLE:")[1]
    return True


def main():
    validate_length(ENTRY)
    validate_structure(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
