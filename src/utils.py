"""
Вспомогательные утилиты.
"""

from typing import List


def validate_file_paths(filepaths: List[str]) -> bool:
    """
    Проверяет существование файлов.

    Args:
        filepaths: Список путей к файлам

    Returns:
        True если все файлы существуют
    """
    import os

    for filepath in filepaths:
        if not os.path.exists(filepath):
            return False

    return True
