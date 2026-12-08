from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

charts = Path("charts")
charts.mkdir(exist_ok=True)

#1
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, ax = plt.subplots()
ax.plot(days, visitors, marker="o", linewidth=2, color="tab:blue")
ax.set_title("Посещения библиотеки за неделю")
ax.set_xlabel("День недели")
ax.set_ylabel("Посетители, чел.")
ax.grid(True, linestyle="--", alpha=0.6)

fig.tight_layout()
fig.savefig(charts / "01_library.png", dpi=150)
plt.close(fig)

#2
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots()
bars = ax.bar(courses, students, color="tab:green", width=0.6)
ax.bar_label(bars, padding=3)
ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40)

fig.tight_layout()
fig.savefig(charts / "02_courses.png", dpi=150)
plt.close(fig)

#3
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

fig, ax = plt.subplots()
ax.hist(travel_minutes, bins=6, color="tab:orange", edgecolor="black")
ax.set_title("Время на дорогу до университета")
ax.set_xlabel("Время, мин")
ax.set_ylabel("Число студентов")
ax.grid(axis="y", linestyle="--", alpha=0.6)

fig.tight_layout()
fig.savefig(charts / "03_travel_time.png", dpi=150)
plt.close(fig)

#4
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig, ax = plt.subplots()
ax.scatter(study_hours, test_score, s=70, alpha=0.7, color="tab:purple")
ax.set_title("Подготовка и результат теста")
ax.set_xlabel("Подготовка, часы")
ax.set_ylabel("Баллы")
ax.grid(True, linestyle=":", alpha=0.5)

fig.tight_layout()
fig.savefig(charts / "04_study_score.png", dpi=150)
plt.close(fig)

#5
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# Левая панель (из задания 1)
axes[0].plot(days, visitors, marker="o", linewidth=2, color="tab:blue")
axes[0].set_title("Посещения библиотеки за неделю")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")
axes[0].grid(True, linestyle="--", alpha=0.6)

# Правая панель (из задания 2)
bars_right = axes[1].bar(courses, students, color="tab:green", width=0.6)
axes[1].bar_label(bars_right, padding=3)
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")
axes[1].set_ylim(0, 40)

fig.suptitle("Данные студенческого кампуса", fontsize=14, fontweight="bold")
fig.tight_layout()
fig.savefig(charts / "05_two_panels.png", dpi=150)
plt.close(fig)