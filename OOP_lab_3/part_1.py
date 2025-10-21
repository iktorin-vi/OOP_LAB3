import json
import pickle
import xml.etree.ElementTree as ET


class Vector:
    def __init__(self, line_color, length, angle):
        self.line_color = line_color
        self.length = length
        self.angle = angle

    def increase_length(self, factor):
        if factor > 0:
            self.length *= factor

    def decrease_length(self, factor):
        if factor > 0:
            self.length /= factor

    def print_info(self):
        print(f"Вектор(Колір: {self.line_color}, Довжина: {self.length:.2f}, Кут: {self.angle}°)")

    def to_dict(self):
        return {
            "line_color": self.line_color,
            "length": self.length,
            "angle": self.angle
        }

    @staticmethod
    def from_dict(data):
        return Vector(data['line_color'], data['length'], data['angle'])


class VectorEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Vector):
            return obj.to_dict()
        return super().default(obj)


if __name__ == "__main__":

    vectors = [
        Vector("Червоний", 10, 45),
        Vector("Синій", 5, 90),
        Vector("Зелений", 15, 0),
        Vector("Чорний", 7.5, 120),
        Vector("Жовтий", 20, 30)
    ]

    print("--- Початкові дані ---")
    for v in vectors:
        v.print_info()

    # --- Бінарна серіалізація (pickle) ---
    with open("vectors.dat", "wb") as f:
        pickle.dump(vectors, f)
    print("\n[+] Об'єкти серіалізовано у бінарний файл 'vectors.dat'")

    with open("vectors.dat", "rb") as f:
        deserialized_vectors_bin = pickle.load(f)
    print("\n--- Десеріалізовані вектори (бінарний) ---")
    for v in deserialized_vectors_bin:
        v.print_info()

    # --- JSON-серіалізація ---
    with open("vectors.json", "w", encoding="utf-8") as f:
        json.dump(vectors, f, cls=VectorEncoder, indent=4, ensure_ascii=False)
    print("\n[+] Об'єкти серіалізовано у JSON-файл 'vectors.json'")

    with open("vectors.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        deserialized_vectors_json = [Vector.from_dict(item) for item in data]
    print("\n--- Десеріалізовані вектори (JSON) ---")
    for v in deserialized_vectors_json:
        v.print_info()

    # --- XML-серіалізація ---
    root = ET.Element("Vectors")
    for v in vectors:
        vector_elem = ET.SubElement(root, "Vector")
        ET.SubElement(vector_elem, "LineColor").text = v.line_color
        ET.SubElement(vector_elem, "Length").text = str(v.length)
        ET.SubElement(vector_elem, "Angle").text = str(v.angle)

    tree = ET.ElementTree(root)
    tree.write("vectors.xml", encoding="utf-8", xml_declaration=True)
    print("\n[+] Об'єкти серіалізовано у XML-файл 'vectors.xml'")

    tree = ET.parse("vectors.xml")
    root = tree.getroot()
    deserialized_vectors_xml = []
    for vector_elem in root.findall("Vector"):
        color = vector_elem.find("LineColor").text
        length = float(vector_elem.find("Length").text)
        angle = float(vector_elem.find("Angle").text)
        deserialized_vectors_xml.append(Vector(color, length, angle))

    print("\n--- Десеріалізовані вектори (XML) ---")
    for v in deserialized_vectors_xml:
        v.print_info()