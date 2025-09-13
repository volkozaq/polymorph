class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        self.avg_grade = None

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer) and course in self.courses_in_progress
                and course in lecturer.courses_attached):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def avg_stu_grades(self, grades):
        for course, grade in self.grades.items():
            self.avg_grade = sum(grade) / float(len(grade))
        return self.avg_grade

    def __str__(self):
        return (f'Имя: {self.name}{chr(10)}Фамилия: {self.surname}'
                f'{chr(10)}Средняя оценка за домашние задания: '
                f'{self.avg_stu_grades(self.grades)}'
                f'{chr(10)}Курсы в процессе обучения: {", ".join(self.courses_in_progress)}'
                f'{chr(10)}Завершённые курсы: {", ".join(self.finished_courses)}{chr(10)}')

    def __gt__(self, other):
        if self.avg_stu_grades(self.grades) > other.avg_stu_grades(other.grades):
            return True
        else:
            return False

    def __le__(self, other):
        if self.avg_stu_grades(self.grades) < other.avg_stu_grades(other.grades):
            return True
        else:
            return False

    def __eq__(self, other):
        if self.avg_stu_grades(self.grades) == other.avg_stu_grades(other.grades):
            return True
        else:
            return False



class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
        self.avg_grade = None

    def avg_lec_grades(self, grades):
        for course, grade in self.grades.items():
            self.avg_grade = sum(grade) / float(len(grade))
        return self.avg_grade

    def __str__(self):
        return (f'Имя: {self.name}{chr(10)}Фамилия: {self.surname}{chr(10)}'
                f'Средняя оценка за лекции: {self.avg_lec_grades(self.grades)}{chr(10)}')

    def __gt__(self, other):
        if self.avg_lec_grades(self.grades) > other.avg_lec_grades(other.grades):
            return True
        else:
            return False

    def __le__(self, other):
        if self.avg_lec_grades(self.grades) < other.avg_lec_grades(other.grades):
            return True
        else:
            return False

    def __eq__(self, other):
        if self.avg_lec_grades(self.grades) == other.avg_lec_grades(other.grades):
            return True
        else:
            return False


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
    def __str__(self):
        return f'Имя: {self.name}{chr(10)}Фамилия: {self.surname}{chr(10)}'

    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student) and course in
                self.courses_attached and course in student.courses_in_progress):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

reviewer.rate_hw(student, 'Python', 9)
student.rate_lecture(lecturer, 'Python', 8)



print(reviewer)
print(student)
print(lecturer)


