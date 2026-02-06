"""
Модуль для загрузки данных из CSV файлов.
"""

import csv
import os
from typing import List, Dict, Any


def load_csv_file(filepath: str) -> List[Dict[str, Any]]:
    """
    Загружает данные из одного CSV файла.

    Args:
        filepath: Путь к CSV файлу

    Returns:
        Список словарей с данными

    Raises:
        FileNotFoundError: Если файл не найден
        Exception: При ошибках чтения CSV
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Файл не найден: {filepath}")

    data = []
    with open(filepath, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # Конвертируем числовые поля
            converted_row = {}
            for key, value in row.items():
                try:
                    # Пытаемся конвертировать в float, если это число
                    if key in [
                        "gdp",
                        "gdp_growth",
                        "inflation",
                        "unemployment",
                        "population",
                    ]:
                        converted_row[key] = float(value)
                    elif key == "year":
                        converted_row[key] = int(value)
                    else:
                        converted_row[key] = value
                except (ValueError, TypeError):
                    converted_row[key] = value

            data.append(converted_row)

    return data


def load_csv_files(filepaths: List[str]) -> List[Dict[str, Any]]:
    """
    Загружает данные из нескольких CSV файлов.

    Args:
        filepaths: Список путей к CSV файлам

    Returns:
        Объединенный список данных из всех файлов
    """
    all_data = []
    for filepath in filepaths:
        data = load_csv_file(filepath)
        all_data.extend(data)

    return all_data
