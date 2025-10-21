from datetime import datetime

class Student:
    def __init__(self, last_name, first_name, course, student_id, birth_date):
        self.last_name = last_name
        self.first_name = first_name
        self.course = course
        self.student_id = student_id
        self.birth_date = birth_date

    def to_dict(self):
        return {
            "last_name": self.last_name,
            "first_name": self.first_name,
            "course": self.course,
            "student_id": self.student_id,
            "birth_date": self.birth_date.strftime('%Y %m %d')
        }

    @staticmethod
    def from_dict(data):
        return Student(
            data['last_name'],
            data['first_name'],
            data['course'],
            data['student_id'],
            datetime.strptime(data['birth_date'], '%Y %m %d')
        )