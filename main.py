import os

TEXT = (
    "You have read all day. Thousands of pages, and every one of them "
    "wanted something from you. This one is only here to say thank you, "
    "and to ask for nothing back. You can stop weighing words now. "
    "Let the lamp stay on a little longer, and the cup beside you keep "
    "its warmth. Outside, the evening is doing its slow work; in here, "
    "only this page is left, and it is yours to keep. Rest now. The last "
    "word of the day can be a quiet one."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
