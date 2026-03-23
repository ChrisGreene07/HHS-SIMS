from .timetable import Timetable
import modules.teachers as teachers

class Teacher:
    def __init__(self, teacher_id, name, department, email, admin=False):
        self.id = teacher_id
        self.name = name
        self.department = department
        self.email = email
        self.admin = bool(admin)

        self._timetable = None
        self.type = "teacher"
    
    def get_full_name(self):
        return self.name

    def get_display_name(self):
        return f"{self.name} ({self.id})"

    def get_timetable(self):
        if not self._timetable:
            self._timetable = Timetable(self.id, "teacher")

        return self._timetable.get_lessons()

    def _generate_initials(self, all_teachers):
        parts = self.name.strip().split()
        if len(parts) >= 2:
            base = (parts[0][0] + parts[-1][:2]).upper()
        else:
            base = parts[0][:3].upper()
        existing = {str(t['teacher_id']).upper() for t in all_teachers}
        candidate = base
        suffix = 2
        while candidate in existing:
            candidate = base[:2] + str(suffix)
            suffix += 1
        return candidate

    def save(self):
        all_teachers = teachers._load()

        if not self.id:
            self.id = self._generate_initials(all_teachers)
            all_teachers.append({
                'teacher_id': self.id,
                'name': self.name,
                'department': self.department,
                'email': self.email,
                'admin': self.admin
            })
        else:
            for t in all_teachers:
                if str(t['teacher_id']) == str(self.id):
                    t['name'] = self.name
                    t['department'] = self.department
                    t['email'] = self.email
                    t['admin'] = self.admin
                    break

        teachers.save(all_teachers)