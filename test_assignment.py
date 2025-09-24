import pytest
from assignment import Person, Student, Teacher, GraduateStudent, display_role


def test_person_creation_and_intro():
    p = Person("Alice", 30)
    assert p.introduce() == "Hi, I am Alice, 30 years old."


def test_student_enroll_and_courses_and_gpa():
    s = Student("Bob", 20, "S-123", gpa=3.0)
    assert Student.is_valid_id("S-123")
    s.enroll_course("Math")
    s.enroll_course("Physics")
    assert s.show_courses() == ["Math", "Physics"]
    assert s.gpa == 3.0
    s.gpa = 4.0
    assert s.gpa == 4.0


def test_student_gpa_invalid():
    with pytest.raises(ValueError):
        Student("C", 19, "S-1", gpa=4.5)
    s = Student("D", 19, "S-2", gpa=2.0)
    with pytest.raises(ValueError):
        s.gpa = -1
    with pytest.raises(ValueError):
        s.gpa = "not-a-number"


def test_teacher_introduce_and_display_role():
    t = Teacher("Dr. Smith", 50, "E-200", "Physics")
    assert t.introduce() == "I am Professor Dr. Smith, teaching Physics."
    assert display_role(t) == t.introduce()


def test_student_display_role_and_total_count():
    # Resetting total counter is not supported; we assert relative increases instead
    before = Person.get_total_people()
    s = Student("Eve", 21, "S-999", gpa=3.2)
    assert "Student Eve" in display_role(s)
    assert Person.get_total_people() == before + 1


def test_graduate_student_has_thesis():
    g = GraduateStudent("Cara", 26, "S-101", "AI for Education", gpa=3.8)
    assert "thesis" in display_role(g)
