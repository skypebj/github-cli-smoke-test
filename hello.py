"""GitHub CLI smoke test script."""

import platform
import sys


def main() -> None:
    print("Hello from github-cli-smoke-test!")
    print(f"Python: {sys.version.split()[0]}")
    print(f"Platform: {platform.system()} {platform.release()}")
    print("Status: OK")


if __name__ == "__main__":
    main()
