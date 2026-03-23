class Lesson:
    def __init__(self, class_id, subject, room_id, week, day, period, teacher_id=None):
        self.class_id = class_id
        self.subject = subject
        self.room_id = room_id
        self.week = week
        self.day = day
        self.period = period
        self.teacher_id = teacher_id