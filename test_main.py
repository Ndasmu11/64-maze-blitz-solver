import os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "main.py")


def run(batch):
    return subprocess.run([sys.executable, ENTRY], input=batch,
                          capture_output=True, check=True).stdout.decode().split()


def main():
    # sample from the brief
    sample = b"2\n4 5\nS.#..\n..#..\n.#..E\n.....\n3 3\nS#E\n###\n...\n"
    assert run(sample) == ["8", "-1"], run(sample)
    # one maze, answer 1, and an unreachable one
    assert run(b"1\n2 2\nSE\n..\n") == ["1"]
    assert run(b"1\n3 3\nS##\n###\n##E\n") == ["-1"]
    # 120-wide corridor with no walls: 119 steps
    row = "S" + "." * 118 + "E"
    assert run(b"1\n2 120\n" + row.encode() + b"\n" + b"." * 120 + b"\n") == ["119"]
    print("all checks passed")


if __name__ == "__main__":
    main()
