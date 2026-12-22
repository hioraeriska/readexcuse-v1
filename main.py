import os

OPENING = "Your text arrived while my mum was reading my notifications aloud "
MIDDLE = "to her book club, and by chapter three, Margaret had voted that I "
PUNCH = 'should reply "per my last silence."'
EXCUSE = OPENING + MIDDLE + PUNCH


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
