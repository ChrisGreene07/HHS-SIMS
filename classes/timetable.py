from json import load
from .lesson import Lesson

class Timetable:
    def __init__(self, userId, userType, data=None):
        
        if data == None:
            with open('data/timetable.txt', 'r') as f:
                timetable_data = list(load(f))

            with open('data/student_class.txt', 'r') as f:
                student_class_data = list(load(f))
            
            with open('data/classes.txt', 'r') as f:
                classes_data = list(load(f))
            
            data = []
            if userType == "student":
                for entry in student_class_data:
                    if int(entry['studentId']) == int(userId):
                        class_code = entry['classId']
                        for tt_entry in timetable_data:
                            if tt_entry['class_id'] == class_code:
                                class_info = None
                                for cls in classes_data:
                                    if cls['class_id'] == class_code:
                                        class_info = cls
                                        break
                                lesson = Lesson(
                                    class_id=tt_entry['class_id'],
                                    subject=class_info.get('subject') if class_info else None,
                                    room_id=tt_entry.get('room_id'),
                                    week=tt_entry['week'],
                                    day=tt_entry['day'],
                                    period=tt_entry['period'],
                                    teacher_id=tt_entry.get('teacher_id')
                                )
                                data.append(lesson)
            else:
                for entry in timetable_data:
                    if str(entry['teacher_id']) == str(userId):
                        class_info = None
                        for cls in classes_data:
                            if cls['class_id'] == entry['class_id']:
                                class_info = cls
                                break
                        lesson = Lesson(
                            class_id=entry['class_id'],
                            subject=class_info.get('subject') if class_info else None,
                            room_id=entry.get('room_id'),
                            week=entry['week'],
                            day=entry['day'],
                            period=entry['period'],
                            teacher_id=entry.get('teacher_id')
                        )
                        data.append(lesson)
        
        self.__id = userId
        self.__type = userType
        self.__lessons = data
        
    def get_lessons(self):
        return self.__lessons