from json import load, dump
with open('data/classes.txt', 'r') as f:
    classes_data = list(load(f))

with open('data/student_class.txt', 'r') as f:
    student_class_data = list(load(f))

with open('data/students.txt', 'r') as f:
    students_data = list(load(f))


def _reload():
    global classes_data
    with open('data/classes.txt', 'r') as f:
        classes_data = list(load(f))


def save_class(class_id, subject):
    _reload()
    for c in classes_data:
        if c['class_id'] == class_id:
            c['subject'] = subject
            break
    else:
        classes_data.append({
            'class_id': class_id,
            'subject': subject,
            'year_group': None,
            'subject_code': None
        })
    with open('data/classes.txt', 'w') as f:
        dump(classes_data, f, indent=2)


def add_student_to_class(student_id, class_id):
    with open('data/student_class.txt', 'r') as f:
        sc_data = list(load(f))
    for entry in sc_data:
        if int(entry['studentId']) == int(student_id) and entry['classId'] == class_id:
            return  # already enrolled
    sc_data.append({'studentId': student_id, 'classId': class_id})
    with open('data/student_class.txt', 'w') as f:
        dump(sc_data, f, indent=4)


def remove_student_from_class(student_id, class_id):
    with open('data/student_class.txt', 'r') as f:
        sc_data = list(load(f))
    sc_data = [e for e in sc_data
               if not (int(e['studentId']) == int(student_id) and e['classId'] == class_id)]
    with open('data/student_class.txt', 'w') as f:
        dump(sc_data, f, indent=4)

def get(id=None):
    if id:
        for class_ in classes_data:
            if class_['class_id'] == id:
                student_ids = []
                students = []
                for sc in student_class_data:
                    if sc['classId'] == id and sc['studentId'] not in student_ids:
                        student_ids.append(sc['studentId'])

                for student_id in student_ids:
                    for student in students_data:
                        if student['studentId'] == student_id:
                            students.append(student)
                            break
                    
                return class_, students
        return None

    return classes_data