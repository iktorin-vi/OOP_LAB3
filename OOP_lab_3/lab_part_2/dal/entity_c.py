class EntityContext:
    def __init__(self, data_provider):
        self._provider = data_provider

    def get_all_students(self, file_path):
        return self._provider.deserialize(file_path)

    def save_all_students(self, students, file_path):
        self._provider.serialize(students, file_path)