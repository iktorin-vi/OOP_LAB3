from dal.entity_c import EntityContext

class StudentService:
    def __init__(self, provider, file_path):
        self._context = EntityContext(provider)
        self._file_path = file_path

    def get_all_students(self):
        return self._context.get_all_students(self._file_path)

    def add_student(self, student):
        students = self.get_all_students()
        students.append(student)
        self._context.save_all_students(students, self._file_path)

    def get_second_year_students_born_in_winter(self):
        all_students = self.get_all_students()
        winter_students = []
        for s in all_students:
            if s.course == 2 and s.birth_date.month in [12, 1, 2]:
                winter_students.append(s)
        return winter_students