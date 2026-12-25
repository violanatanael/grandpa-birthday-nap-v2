import os
import shutil


def main():
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    assert os.path.getsize(src) <= 1048576
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
