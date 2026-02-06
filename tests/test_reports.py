"""
Тесты для отчетов.
"""

import pytest
from src.reports.average_gdp import AverageGDPReport


@pytest.fixture
def sample_data():
    """Тестовые данные."""
    return [
        {"country": "USA", "gdp": 100.0},
        {"country": "USA", "gdp": 200.0},
        {"country": "China", "gdp": 150.0},
        {"country": "China", "gdp": 250.0},
        {"country": "Germany", "gdp": 50.0},
    ]


@pytest.fixture
def average_gdp_report():
    """Фикстура для отчета."""
    return AverageGDPReport()


def test_average_gdp_generate(average_gdp_report, sample_data):
    """Тест генерации отчета о среднем ВВП."""
    result = average_gdp_report.generate(sample_data)

    # Проверяем количество стран
    assert len(result) == 3

    # Проверяем сортировку по убыванию
    assert result[0][0] == "China"  # (150+250)/2 = 200
    assert result[1][0] == "USA"  # (100+200)/2 = 150
    assert result[2][0] == "Germany"  # 50

    # Проверяем вычисление средних
    china_avg = next(avg for country, avg in result if country == "China")
    assert china_avg == 200.0

    usa_avg = next(avg for country, avg in result if country == "USA")
    assert usa_avg == 150.0


def test_average_gdp_empty_data(average_gdp_report):
    """Тест с пустыми данными."""
    result = average_gdp_report.generate([])
    assert result == []


def test_average_gdp_missing_gdp(average_gdp_report):
    """Тест с отсутствующим полем gdp."""
    data = [
        {"country": "USA", "other_field": 100},
        {"country": "China"},
    ]

    result = average_gdp_report.generate(data)
    assert result == []
