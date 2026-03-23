from .timetable import Timetable

import modules.students as students

class Student:
    def __init__(self, studentId, forename, surname, dob, gender, year):
        self.id = studentId
        self.forename = forename
        self.surname = surname
        self.dob = dob
        self.gender = gender
        self.year = year
        self._timetable = None
        self.type = "student"
    
    def get_full_name(self):
        return f"{self.forename} {self.surname}"

    def get_display_name(self):
        return f"{self.surname} {self.forename} ({self.id})"

    def get_timetable(self):
        if not self._timetable:
            self._timetable = Timetable(self.id, "student")

        return self._timetable.get_lessons()
    
    def save(self):
        allStudents = students._load()
        
        if not self.id:
            maxId = 0
            for student in allStudents:
                if int(student['studentId']) > maxId:
                    maxId = int(student['studentId'])
            self.id = maxId + 1
            allStudents.append({
                'studentId': self.id,
                'forename': self.forename,
                'surname': self.surname,
                'dob': self.dob,
                'gender': self.gender,
                'year': self.year
            })
        else:
            for student in allStudents:
                if int(student['studentId']) == int(self.id):
                    student['forename'] = self.forename
                    student['surname'] = self.surname
                    student['dob'] = self.dob
                    student['gender'] = self.gender
                    student['year'] = self.year
                    break
                
        students.save(allStudents)        