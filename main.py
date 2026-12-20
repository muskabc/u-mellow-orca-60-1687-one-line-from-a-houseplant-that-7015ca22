import os

LINE = (
    "You moved me behind the couch for guests, put a plastic plant on my sill, "
    "and water me when guilt strikes — I've stopped leaning toward the light."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    try:
        for name in os.listdir(out_dir):
            path = os.path.join(out_dir, name)
            try:
                if os.path.isfile(path):
                    os.remove(path)
            except OSError:
                pass
    except OSError:
        pass
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
