import os

LINE = "Sorry I missed the 9, at 8:54 the bathroom queue stalled while Dad read a shampoo bottle out loud like breaking news."


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
