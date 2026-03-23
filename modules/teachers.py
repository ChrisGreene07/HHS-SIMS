from json import load, dump
from classes.teacher import Teacher


def _load():
    with open('data/teachers.txt', 'r') as f:
        return list(load(f))


def _to_teacher(t):
    return Teacher(
        teacher_id=t['teacher_id'],
        name=t['name'],
        department=t['department'],
        email=t['email'],
        admin=t.get('admin', False)
    )


def get(id=None):
    teachers_data = _load()
    if id:
        for teacher in teachers_data:
            if teacher['teacher_id'] == id:
                return _to_teacher(teacher)
        return None
    return [_to_teacher(t) for t in teachers_data]


def save(teachers):
    with open('data/teachers.txt', 'w') as f:
        dump([{
            'teacher_id': t['teacher_id'],
            'name': t['name'],
            'department': t['department'],
            'email': t['email'],
            'admin': t.get('admin', False)
        } for t in teachers], f, indent=4)


def delete(teacher_id):
    teachers_data = _load()
    teachers_data = [t for t in teachers_data if str(t['teacher_id']) != str(teacher_id)]
    save(teachers_data)