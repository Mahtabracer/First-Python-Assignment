# Student attributes
"""University people management system.

Provides classes: Person, Student, Teacher, GraduateStudent
and a polymorphic helper `display_role`.
"""

from typing import List


class Person:
    """Base class for people in the university."""

    _total_people = 0

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
        Person._total_people += 1

    def introduce(self) -> str:
        """Return a simple introduction string."""
        return f"Hi, I am {self.name}, {self.age} years old."

    @classmethod
    def get_total_people(cls) -> int:
        """Return total number of Person (and subclass) instances created."""
        return cls._total_people

    def __repr__(self) -> str:  # pragma: no cover - small util
        return f"Person(name={self.name!r}, age={self.age!r})"


class Student(Person):
    """Student extends Person with student-specific attributes."""

    def __init__(self, name: str, age: int, student_id: str, gpa: float = 0.0):
        super().__init__(name, age)
        self.student_id = student_id
        self.course_list: List[str] = []
        self.__gpa = None
        # Use setter to validate initial GPA
        self.gpa = gpa

    def enroll_course(self, course: str) -> None:
        """Enroll the student in a course."""
        if course not in self.course_list:
            self.course_list.append(course)

    def show_courses(self) -> List[str]:
        """Return a copy of the current course list."""
        return list(self.course_list)

    @property
    def gpa(self) -> float:
        """GPA getter (private attribute exposed via property)."""
        return self.__gpa

    @gpa.setter
    def gpa(self, value: float) -> None:
        """GPA setter with validation: 0.0 <= gpa <= 4.0."""
        try:
            val = float(value)
        except Exception:
            raise ValueError("GPA must be a number between 0.0 and 4.0")
        if not (0.0 <= val <= 4.0):
            raise ValueError("GPA must be between 0.0 and 4.0")
        self.__gpa = val

    @staticmethod
    def is_valid_id(student_id: str) -> bool:
        """Return True if `student_id` starts with 'S-'."""
        return isinstance(student_id, str) and student_id.startswith("S-")

    def __repr__(self) -> str:  # pragma: no cover - util
        return (
            f"Student(name={self.name!r}, age={self.age!r}, "
            f"student_id={self.student_id!r}, gpa={self.__gpa!r})"
        )


class Teacher(Person):
    """Teacher extends Person with employee information."""

    def __init__(self, name: str, age: int, employee_id: str, subject: str):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    def introduce(self) -> str:
        """Override introduce for teachers."""
        return f"I am Professor {self.name}, teaching {self.subject}."

    def __repr__(self) -> str:  # pragma: no cover - util
        return (
            f"Teacher(name={self.name!r}, age={self.age!r}, "
            f"employee_id={self.employee_id!r}, subject={self.subject!r})"
        )


class GraduateStudent(Student):
    """GraduateStudent extends Student with a thesis title."""

    def __init__(self, name: str, age: int, student_id: str, thesis_title: str, gpa: float = 0.0):
        super().__init__(name, age, student_id, gpa=gpa)
        self.thesis_title = thesis_title

    def __repr__(self) -> str:  # pragma: no cover - util
        return (
            f"GraduateStudent(name={self.name!r}, age={self.age!r}, "
            f"student_id={self.student_id!r}, thesis_title={self.thesis_title!r})"
        )


def display_role(person: Person) -> str:
    """Polymorphic helper: behaves differently for Student/Teacher.

    - Teacher: return teacher's introduce()
    - GraduateStudent: include thesis title
    - Student: list enrolled courses
    - Other Person: default introduce()
    """
    # GraduateStudent is a Student subclass — check it first for specific behavior
    if isinstance(person, Teacher):
        return person.introduce()
    if isinstance(person, GraduateStudent):
        return f"Graduate Student {person.name}, ID {person.student_id}, thesis: {person.thesis_title}"
    if isinstance(person, Student):
        courses = ", ".join(person.course_list) if person.course_list else "None"
        return f"Student {person.name}, ID {person.student_id}, courses: {courses}"
    return person.introduce()


if __name__ == "__main__":  # small manual smoke/demo
    p = Person("Sarah", 21)
    s = Student("Bob", 20, "S-100", gpa=3.4)
    s.enroll_course("Math")
    t = Teacher("Dr. Smith", 50, "E-200", "Physics")
    g = GraduateStudent("Cara", 26, "S-101", "AI for Education", gpa=3.8)
    print(p.introduce())
    print(s.introduce())
    print(t.introduce())
    print(display_role(s))
    print(display_role(t))
    print(display_role(g))