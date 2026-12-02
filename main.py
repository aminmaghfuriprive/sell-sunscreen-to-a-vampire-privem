"""You're a vampire with a noon wedding to attend — your own. SPF 50: say 'I do' without bursting into flames."""

import os

PITCH = "You're a vampire with a noon wedding to attend — your own. SPF 50: say 'I do' without bursting into flames."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
