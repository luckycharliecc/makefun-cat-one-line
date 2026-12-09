"""Describe Your Cat in One Line — entry program.

Writes one line (136 characters) to /output/entry.txt.
No network, no secrets, no files outside the repository.
"""
import os

LINE = "Lucky, my calico, steals my chair the second I stand up, then looks up with her clover-white chest puffed out like she signed the lease."

def get_line():
    # One line, 136 characters, no trailing newline: the gate counts 1-200 chars.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    return LINE

def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)

if __name__ == "__main__":
    main()
