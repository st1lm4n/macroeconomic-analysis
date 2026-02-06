"""
Отчет по среднему ВВП по странам.
"""

from typing import List, Dict, Any, Tuple
from tabulate import tabulate


class AverageGDPReport:
    """Класс для генерации отчета о среднем ВВП по странам."""

    def generate(self, data: List[Dict[str, Any]]) -> List[Tuple[str, float]]:
        """
        Генерирует отчет о среднем ВВП по странам.

        Args:
            data: Список словарей с данными

        Returns:
            Список кортежей (страна, среднее_ввп), отсортированный по убыванию ВВП
        """
        # Словарь для хранения сумм и количеств по странам
        country_stats = {}

        for row in data:
            country = row["country"]
            gdp = row.get("gdp")

            if gdp is not None:
                if country not in country_stats:
                    country_stats[country] = {"total": 0.0, "count": 0}

                country_stats[country]["total"] += gdp
                country_stats[country]["count"] += 1

        # Вычисляем средние значения
        result = []
        for country, stats in country_stats.items():
            if stats["count"] > 0:
                average_gdp = stats["total"] / stats["count"]
                result.append((country, average_gdp))

        # Сортируем по убыванию среднего ВВП
        result.sort(key=lambda x: x[1], reverse=True)

        return result

    def display(self, result: List[Tuple[str, float]]) -> None:
        """
        Выводит результат в виде таблицы.

        Args:
            result: Результат отчета
        """
        if not result:
            print("Нет данных для отображения")
            return

        # Форматируем данные для таблицы
        table_data = []
        for i, (country, avg_gdp) in enumerate(result, 1):
            # Форматируем ВВП с 2 знаками после запятой
            formatted_gdp = f"{avg_gdp:,.2f}"
            table_data.append([i, country, formatted_gdp])

        # Выводим таблицу
        headers = ["№", "Страна", "Средний ВВП (в млрд $)"]
        print("\n" + "=" * 60)
        print("ОТЧЕТ: Средний ВВП по странам")
        print("=" * 60)
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        print("=" * 60)
        print(f"Всего стран: {len(result)}")
