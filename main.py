import os

# One Packet, One Genius Upgrade: one sentence, 180 characters or fewer.
# Butter-fried kimchi: exact two-minute technique, caramelised edges,
# sensory payoff (spicy, tangy, glossy, sticky red bits) in the last words.
LINE = (
    "Fry chopped kimchi in butter for two minutes until its edges "
    "caramelise, then pour in the broth: spicy, tangy and glossy, "
    "with sticky red bits in every slurp."
)


def main():
    assert 1 <= len(LINE) <= 180
    assert LINE.count(".") == 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
