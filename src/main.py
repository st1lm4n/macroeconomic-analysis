"""
Основной скрипт для анализа макроэкономических данных.
"""

import argparse
import sys
from data_loader import load_csv_files
from reports.average_gdp import AverageGDPReport


def parse_arguments():
    """Парсинг аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Анализ макроэкономических данных")

    parser.add_argument(
        "--files", nargs="+", required=True, help="Пути к CSV файлам с данными"
    )

    parser.add_argument(
        "--report", required=True, help="Название отчета (например: average-gdp)"
    )

    return parser.parse_args()


def main():
    """Основная функция программы."""
    # Парсинг аргументов
    args = parse_arguments()

    # Загрузка данных из всех файлов
    try:
        data = load_csv_files(args.files)
    except FileNotFoundError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка при чтении файлов: {e}", file=sys.stderr)
        sys.exit(1)

    # Выбор и выполнение отчета
    if args.report == "average-gdp":
        report = AverageGDPReport()
    else:
        print(f"Ошибка: Отчет '{args.report}' не поддерживается", file=sys.stderr)
        print("Доступные отчеты: average-gdp", file=sys.stderr)
        sys.exit(1)

    # Генерация и вывод отчета
    try:
        result = report.generate(data)
        report.display(result)
    except Exception as e:
        print(f"Ошибка при генерации отчета: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
