
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from load_data import load_movies

def count_rows(movies: list[dict]) -> int:
    """1. Возвращает количество прочитанных строк."""
    return len(movies)


def total_revenue(movies: list[dict]) -> float:
    """2. Считает общую сумму кассовых сборов (в млн $)."""
    return sum(m["revenue"] for m in movies)


def revenue_by_genre(movies: list[dict]) -> dict[str, float]:
    """Считает суммарные кассовые сборы по каждому основному жанру."""
    totals = {}
    for m in movies:
        genre = m["genre"]
        totals[genre] = totals.get(genre, 0.0) + m["revenue"]
    return totals


def top_genre(movies: list[dict]) -> tuple[str, float]:
    """3. Находит жанр с самыми большими суммарными сборами."""
    totals = revenue_by_genre(movies)
    best_genre = max(totals, key=totals.get)
    return best_genre, totals[best_genre]

def avg_revenue_by_year(movies: list[dict]) -> dict[int, float]:
    """4. Считает средние кассовые сборы по годам."""
    sums = {}
    counts = {}
    for m in movies:
        year = m["year"]
        sums[year] = sums.get(year, 0.0) + m["revenue"]
        counts[year] = counts.get(year, 0) + 1
    return {year: sums[year] / counts[year] for year in sorted(sums)}


def avg_revenue_for_genre(movies: list[dict], target_genre: str) -> float:
    """5. Вспомогательная функция: средние сборы для конкретного жанра."""
    values = [m["revenue"] for m in movies if m["genre"] == target_genre]
    return sum(values) / len(values) if values else 0.0


def avg_revenue_per_minute(movies: list[dict]) -> float:
    """6. Расчётный показатель: средние сборы за 1 минуту хронометража (revenue / runtime)."""
    per_minute = [m["revenue"] / m["runtime"] for m in movies if m["runtime"] > 0]
    return sum(per_minute) / len(per_minute) if per_minute else 0.0

def save_answers(filepath: Path, lines: list[str]) -> None:
    """Печатает результаты в консоль и сохраняет их в файл answers.txt."""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    text = "\n".join(lines)
    print("=== Результаты анализа ===")
    print(text)
    filepath.write_text(text + "\n", encoding="utf-8")

#Построение графиков при помощи Matplotlib