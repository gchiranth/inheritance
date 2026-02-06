class person:
    def __init__(self, name):
        self.name = name
    def display_person(self):
        print("Name:", self.name)
class student(person):
    def __init__(self, name, student_id):
        person.__init__(self, name)
        self.student_id = student_id
    def display_student(self):
        print("Student ID:", self.student_id)
class sportsplayer(person):
    def __init__(self, name, sport_name):
        person.__init__(self, name)
        self.sport_name = sport_name
    def display_sport_player(self):
        print("Sport Name:", self.sport_name)
class collegestudent(student, sportsplayer):
    def __init__(self, name, student_id, sport_name, college_name):
        student.__init__(self, name, student_id)
        sportsplayer.__init__(self, name, sport_name)
        self.college_name = college_name
    def display_college_student(self):
        print("College Name:", self.college_name)
cs = collegestudent("chiranth", 33, "cricket", "BGSIT")
cs.display_person()
cs.display_student()
cs.display_sport_player()
cs.display_college_student()