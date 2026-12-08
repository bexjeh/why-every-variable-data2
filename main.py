import os

# The entry is one fixed line: deterministic, no input, no network.
LINE = "I renamed every variable to data2 because one search now finds all of them, which is 100% discoverability on every metric I track."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
