"""
Тесты для модуля загрузки данных.
"""

import pytest
import tempfile
import csv
import os
from src.data_loader import load_csv_file, load_csv_files


@pytest.fixture
def sample_csv_file():
    """Создает временный CSV файл с тестовыми данными."""
    content = """country,year,gdp,gdp_growth,inflation,unemployment,population,continent
United States,2023,25462,2.1,3.4,3.7,339,North America
China,2023,17963,5.2,2.5,5.2,1425,Asia"""

    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        f.write(content)
        temp_path = f.name

    yield temp_path

    # Удаляем временный файл
    os.unlink(temp_path)


def test_load_csv_file(sample_csv_file):
    """Тест загрузки одного CSV файла."""
    data = load_csv_file(sample_csv_file)

    assert len(data) == 2
    assert data[0]["country"] == "United States"
    assert data[0]["gdp"] == 25462.0
    assert data[0]["year"] == 2023
    assert data[1]["country"] == "China"


def test_load_csv_file_nonexistent():
    """Тест загрузки несуществующего файла."""
    with pytest.raises(FileNotFoundError):
        load_csv_file("nonexistent.csv")


def test_load_csv_files(sample_csv_file):
    """Тест загрузки нескольких CSV файлов."""
    # Создаем второй временный файл
    content2 = """country,year,gdp,gdp_growth,inflation,unemployment,population,continent
Germany,2023,4086,-0.3,6.2,3.0,83,Europe"""

    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        f.write(content2)
        temp_path2 = f.name

    try:
        data = load_csv_files([sample_csv_file, temp_path2])

        assert len(data) == 3
        assert data[2]["country"] == "Germany"
        assert data[2]["gdp"] == 4086.0
    finally:
        os.unlink(temp_path2)
