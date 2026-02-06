#!/usr/bin/env python3
"""
Пример запуска скрипта.
"""

import subprocess
import sys


def main():
    print("Пример 1: Запуск с двумя файлами")
    print("-" * 50)

    cmd = [
        sys.executable,
        "src/main.py",
        "--files",
        "examples/economic1.csv",
        "examples/economic2.csv",
        "--report",
        "average-gdp",
    ]

    subprocess.run(cmd)


if __name__ == "__main__":
    main()
