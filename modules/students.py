from json import load, dump
from classes.student import Student


def _load():
    with open('data/students.txt', 'r') as f:
        return list(load(f))


def get(id=None):
    students_data = _load()
    if id:
        for student in students_data:
            if student['studentId'] == id:
                return Student(**student)
        return None
    return [Student(**student) for student in students_data]


def save(students):
    with open('data/students.txt', 'w') as f:
        dump([{
            'studentId': student['studentId'],
            'forename': student['forename'],
            'surname': student['surname'],
            'dob': student['dob'],
            'gender': student['gender'],
            'year': student['year']
        } for student in students], f, indent=4)


def delete(student_id):
    students_data = _load()
    students_data = [s for s in students_data if str(s['studentId']) != str(student_id)]
    save(students_data)