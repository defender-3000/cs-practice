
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