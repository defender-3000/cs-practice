import csv
from pathlib import Path


def load_movies(filepath: str | Path) -> list[dict]:
    movies = []

    with open(filepath, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                year = int(row["Year"])
                runtime = float(row["Runtime (Minutes)"])
                revenue = float(row["Revenue (Millions)"])
                rating = float(row["Rating"])
            except (ValueError, KeyError):
                continue

            raw_genre = row.get("Genre", "").strip()
            main_genre = raw_genre.split(",")[0].strip() if raw_genre else "Unknown"
            title = row.get("Title", "").strip()

            movies.append({
                "title": title,
                "genre": main_genre,
                "year": year,
                "runtime": runtime,
                "revenue": revenue,
                "rating": rating,
            })

    return movies


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent
    csv_path = base_dir / "data" / "IMDB-Movie-Data.csv"

    data = load_movies(csv_path)
    print(f"Успешно загружено строк: {len(data)}")
    if data:
        print("Пример первой записи:", data[0])