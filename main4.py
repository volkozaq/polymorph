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


def stu_avg(stu_list, course_name):
    avg = 0
    index = 1
    for student in stu_list:
        if course_name in student.grades:
            avg += sum(student.grades[course_name]) / float(len(student.grades[course_name]))
            avg = avg / index
            index += 1
    print(avg)

def lec_avg(lec_list, course_name):
    avg = 0
    index = 1
    for lecturer in lec_list:
        if course_name in lecturer.grades:
            avg += sum(lecturer.grades[course_name]) / float(len(lecturer.grades[course_name]))
            avg = avg / index
            index += 1
    print(avg)

lecturer_ivanov = Lecturer('Иван', 'Иванов')
lecturer_ivanov.courses_attached += ['Python', 'C++']
lecturer_petrov = Lecturer('Пётр', 'Петров')
lecturer_petrov.courses_attached += ['Python', 'Java']

reviewer_maskov = Reviewer('Анатолий', 'Масков')
reviewer_maskov.courses_attached += ['Python', 'C++']
reviewer_pechkin = Reviewer('Василий', 'Печкин')
reviewer_pechkin.courses_attached += ['Python', 'Java']


student_alyoh = Student('Ольга', 'Алёхина', 'Ж')
student_alyoh.courses_in_progress += ['Python', 'Java']
student_alyoh.finished_courses += ['C++']
student_sidor = Student('Игорь', 'Сидоров', 'М')
student_sidor.courses_in_progress += ['Python', 'Java']
student_sidor.finished_courses += ['C++']

reviewer_maskov.rate_hw(student_sidor, 'Python', 7)
reviewer_pechkin.rate_hw(student_sidor, 'Python', 9)
reviewer_pechkin.rate_hw(student_alyoh, 'Python', 7)
reviewer_maskov.rate_hw(student_alyoh, 'Python', 9)

student_alyoh.rate_lecture(lecturer_petrov, 'Python',10)
student_sidor.rate_lecture(lecturer_petrov, 'Python', 8)
student_alyoh.rate_lecture(lecturer_ivanov, 'Python', 9)
student_sidor.rate_lecture(lecturer_ivanov,'Python', 7)

print(reviewer_maskov)
print(reviewer_pechkin)
print(student_sidor)
print(student_alyoh)
print(lecturer_ivanov)
print(lecturer_petrov)
print(student_alyoh < student_sidor)
print(lecturer_ivanov > lecturer_petrov)
print(lecturer_ivanov == lecturer_petrov)

student_list = [student_alyoh, student_sidor]

lecturer_list = [lecturer_petrov, lecturer_ivanov]

stu_avg(student_list, 'Python')

lec_avg(lecturer_list, 'Python')