import os
import stat

ENTRY = (
    "Mon Later. Tue Later. Wed my vows vanished. "
    "Thu my bride said 'I do' to a spinner; priest froze, organ died. "
    "Fri it wanted cake. Sat it moved in. Sun: restart. I clicked Later."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
