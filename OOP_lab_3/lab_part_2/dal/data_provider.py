import abc
import json
from entities.student import Student

class IDataProvider(abc.ABC):
    @abc.abstractmethod
    def serialize(self, data, file_path):
        pass

    @abc.abstractmethod
    def deserialize(self, file_path):
        pass

class JsonDataProvider(IDataProvider):
    def serialize(self, data, file_path):
        # Перетворюємо список об'єктів у список словників
        dict_list = [item.to_dict() for item in data]
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(dict_list, f, indent=4, ensure_ascii=False)

    def deserialize(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Student.from_dict(item) for item in data]
        except FileNotFoundError:
            return []