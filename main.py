"""Describe Your Cat in One Line — entry program.

Writes one line (136 characters) to /output/entry.txt.
No network, no secrets, no files outside the repository.
"""
import os

LINE = "Lucky, my calico, steals my chair the second I stand up, then looks up with her clover-white chest puffed out like she signed the lease."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
