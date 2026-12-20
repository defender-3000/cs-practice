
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

#Работа с Numpy

def run_numpy_analysis(movies: list[dict]) -> None:
    """Выполняет операции над одномерным массивом и 2D-таблицей NumPy."""
    print("\n=== Блок NumPy ===")

    # Одномерный массив кассовых сборов
    values = np.array([m["revenue"] for m in movies], dtype=float)
    print("Форма массива сборов:", values.shape)
    print(f"Средние сборы: {values.mean():.2f} млн $, максимум: {values.max():.2f} млн $")

    above_average = values[values > values.mean()]
    print("Фильмов со сборами выше среднего:", len(above_average))

    # Двумерная таблица из двух числовых столбцов: длительность (мин) и сборы (млн $)
    table = np.array([[m["runtime"], m["revenue"]] for m in movies], dtype=float)
    print("Форма таблицы (длительность, сборы):", table.shape)
    print("Первые три строки и два столбца:\n", table[:3, :2])

#Построение графиков при помощи Matplotlib

def build_charts(movies: list[dict], charts_dir: Path) -> None:
    """Строит и сохраняет 4 обязательных графика в папку charts/."""
    charts_dir.mkdir(parents=True, exist_ok=True)

    # График 1: Линия — средние сборы по годам
    yearly_avg = avg_revenue_by_year(movies)
    years = list(yearly_avg.keys())
    year_values = list(yearly_avg.values())

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(years, year_values, marker="o", linewidth=2, color="#1f77b4")
    ax.set_title("Средние кассовые сборы фильмов по годам (2006–2016)")
    ax.set_xlabel("Год выхода")
    ax.set_ylabel("Средние сборы, млн $")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.savefig(charts_dir / "01_revenue_by_year.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # График 2: Столбцы — суммарные сборы по жанрам (ось Y начинается с нуля)
    genre_totals = revenue_by_genre(movies)
    sorted_genres = sorted(genre_totals.items(), key=lambda x: x[1], reverse=True)
    categories = [item[0] for item in sorted_genres]
    cat_values = [item[1] for item in sorted_genres]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(categories, cat_values, color="#2ca02c")
    ax.set_ylim(bottom=0)
    ax.set_title("Суммарные кассовые сборы по основным жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Сборы, млн $")
    plt.xticks(rotation=45, ha="right")
    fig.savefig(charts_dir / "02_revenue_by_genre.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # График 3: Гистограмма — распределение кассовых сборов
    revenues = [m["revenue"] for m in movies]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(revenues, bins=25, color="#ff7f0e", edgecolor="black")
    ax.set_title("Распределение кассовых сборов фильмов")
    ax.set_xlabel("Кассовые сборы, млн $")
    ax.set_ylabel("Количество фильмов")
    fig.savefig(charts_dir / "03_revenue_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # График 4: Точки (scatter) — зависимость сборов от длительности фильма
    runtimes = [m["runtime"] for m in movies]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(runtimes, revenues, alpha=0.6, color="#9467bd")
    ax.set_title("Зависимость кассовых сборов от длительности фильма")
    ax.set_xlabel("Длительность, мин")
    ax.set_ylabel("Кассовые сборы, млн $")
    ax.grid(True, linestyle="--", alpha=0.4)
    fig.savefig(charts_dir / "04_runtime_vs_revenue.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    print(f"\nГрафики успешно сохранены в папку: {charts_dir}")

def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    csv_path = base_dir / "data" / "IMDB-Movie-Data.csv"
    answers_path = base_dir / "results" / "answers.txt"
    charts_dir = base_dir / "charts"

    movies = load_movies(csv_path)

    # Считаем 6 показателей
    total_count = count_rows(movies)
    sum_rev = total_revenue(movies)
    best_genre, best_genre_rev = top_genre(movies)
    yearly = avg_revenue_by_year(movies)
    rev_2016 = yearly.get(2016, 0.0)
    action_avg = avg_revenue_for_genre(movies, "Action")
    comedy_avg = avg_revenue_for_genre(movies, "Comedy")
    per_min = avg_revenue_per_minute(movies)

    answer_lines = [
        f"Строк в файле (с известными сборами): {total_count}",
        f"Общие кассовые сборы: {sum_rev:.2f} млн $",
        f"Самый кассовый жанр: {best_genre} ({best_genre_rev:.2f} млн $)",
        f"Средние сборы в 2016 году: {rev_2016:.2f} млн $",
        f"Сравнение жанров (средние сборы): Action — {action_avg:.2f} млн $, Comedy — {comedy_avg:.2f} млн $",
        f"Средние сборы за 1 минуту фильма: {per_min:.2f} млн $/мин",
    ]

    save_answers(answers_path, answer_lines)
    run_numpy_analysis(movies)
    build_charts(movies, charts_dir)


if __name__ == "__main__":
    main()