import sys
import os
from datetime import datetime

# Додаємо корінь проєкту до шляхів Python, щоб імпорти працювали
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from service.student_service import StudentService
from dal.data_provider import JsonDataProvider  # Можна додати й інші
from entities.student import Student


class Menu:
    def __init__(self):
        self._student_service = None

    def initialize_data(self):
        """Заповнює файл початковими даними, якщо він порожній."""
        if not self._student_service.get_all_students():
            print("Створюю початкові дані...")
            initial_students = [
                Student("Петренко", "Іван", 2, "KB123", datetime(2004, 1, 15)),
                Student("Іванова", "Марія", 2, "KB124", datetime(2004, 7, 20)),
                Student("Сидоренко", "Олег", 3, "KB125", datetime(2003, 12, 5)),
                Student("Коваленко", "Анна", 2, "KB126", datetime(2004, 2, 25))
            ]
            for student in initial_students:
                self._student_service.add_student(student)

    def run(self):
        file_type = input("Оберіть тип файлу для збереження (json): ").lower()

        # Вибір провайдера даних
        if file_type == "json":
            provider = JsonDataProvider()
            file_name = "students.json"
        else:
            print("Непідтримуваний тип. Використовується JSON за замовчуванням.")
            provider = JsonDataProvider()
            file_name = "students.json"

        self._student_service = StudentService(provider, file_name)
        self.initialize_data()

        while True:
            print("\n--- Головне меню ---")
            print("1. Показати всіх студентів")
            print("2. Знайти студентів 2-го курсу, що народились взимку")
            print("3. Вихід")

            choice = input("Ваш вибір: ")
            if choice == '1':
                self.show_all_students()
            elif choice == '2':
                self.find_winter_students()
            elif choice == '3':
                break
            else:
                print("Невірний вибір. Спробуйте ще раз.")

    def show_all_students(self):
        students = self._student_service.get_all_students()
        if not students:
            print("Список студентів порожній.")
            return

        print("\n--- Список всіх студентів ---")
        for s in students:
            print(f"{s.last_name} {s.first_name}, Курс: {s.course}, "
                  f"Дата народження: {s.birth_date.strftime('%Y %m %d')}")

    def find_winter_students(self):
        winter_students = self._student_service.get_second_year_students_born_in_winter()
        print(f"\n--- Студенти 2-го курсу, народжені взимку ({len(winter_students)} знайдено) ---")
        if not winter_students:
            print("Такі студенти не знайдені.")
            return

        for s in winter_students:
            print(f"{s.last_name} {s.first_name}, "
                  f"Дата народження: {s.birth_date.strftime('%Y %m %d')}")


if __name__ == "__main__":
    menu = Menu()
    menu.run()