from sqlalchemy import (
    create_engine,
    String,
    Integer,
    ForeignKey,
    Table,
    Column,
    select
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    Session
)
from typing import List

engine = create_engine("sqlite:///:memory:", echo=False)


class Base(DeclarativeBase):
    pass


# Association table for Student ↔ Course (many-to-many)
student_courses = Table(
    "student_courses",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True),
)


# Department Model
class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    teachers: Mapped[List["Teacher"]] = relationship(
        back_populates="department"
    )


# Teacher Model
class Teacher(Base):
    __tablename__ = "teachers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)

    department_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("departments.id")
    )

    department: Mapped["Department"] = relationship(
        back_populates="teachers"
    )

    courses: Mapped[List["Course"]] = relationship(
        back_populates="teacher"
    )


# Course Model
class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)

    teacher_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("teachers.id")
    )

    teacher: Mapped["Teacher"] = relationship(
        back_populates="courses"
    )

    students: Mapped[List["Student"]] = relationship(
        secondary=student_courses,
        back_populates="courses"
    )


# Student Model
class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    name: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    courses: Mapped[List["Course"]] = relationship(
        secondary=student_courses,
        back_populates="students"
    )


# Test Block
if __name__ == "__main__":
    Base.metadata.create_all(engine)

    with Session(engine) as session:

        # Departments
        cs = Department(name="Computer Science")
        math = Department(name="Mathematics")

        session.add_all([cs, math])
        session.flush()

        # Teachers
        t1 = Teacher(name="Dr. Alice Park", department_id=cs.id)
        t2 = Teacher(name="Prof. Bob Chen", department_id=cs.id)
        t3 = Teacher(name="Dr. Carol White", department_id=math.id)
        t4 = Teacher(name="Prof. Dan Rivera", department_id=math.id)

        session.add_all([t1, t2, t3, t4])
        session.flush()

        # Courses
        c1 = Course(title="Intro to Python", teacher_id=t1.id)
        c2 = Course(title="Data Structures", teacher_id=t1.id)
        c3 = Course(title="Web Development", teacher_id=t2.id)
        c4 = Course(title="Calculus I", teacher_id=t3.id)
        c5 = Course(title="Linear Algebra", teacher_id=t4.id)

        session.add_all([c1, c2, c3, c4, c5])
        session.flush()

        # Students
        s1 = Student(name="Zoe Adams", email="zoe@school.edu")
        s2 = Student(name="Raj Patel", email="raj@school.edu")
        s3 = Student(name="Nina Brown", email="nina@school.edu")
        s4 = Student(name="Marco Diaz", email="marco@school.edu")
        s5 = Student(name="Yuki Tanaka", email="yuki@school.edu")
        s6 = Student(name="Olu Okafor", email="olu@school.edu")

        session.add_all([s1, s2, s3, s4, s5, s6])
        session.flush()

        # Student Enrollments
        s1.courses.append(c1)
        s1.courses.append(c2)

        s2.courses.append(c1)
        s2.courses.append(c3)

        s3.courses.append(c1)
        s3.courses.append(c4)

        s4.courses.append(c2)
        s4.courses.append(c3)
        s4.courses.append(c5)

        s5.courses.append(c1)
        s5.courses.append(c2)
        s5.courses.append(c3)
        s5.courses.append(c5)

        s6.courses.append(c1)
        s6.courses.append(c4)
        s6.courses.append(c5)

        session.commit()

    # Demo 1
    print("=== Departments and Teachers ===")

    with Session(engine) as session:
        departments = session.scalars(
            select(Department)
        ).all()

        for department in departments:
            print(f"\n{department.name}")

            for teacher in department.teachers:
                print(f"  - {teacher.name}")

    print()

    # Demo 2
    print("=== Teachers and Their Courses ===")

    with Session(engine) as session:
        teachers = session.scalars(
            select(Teacher)
        ).all()

        for teacher in teachers:
            print(f"\n{teacher.name}")

            for course in teacher.courses:
                print(f"  - {course.title}")

    print()

    # Demo 3
    print("=== Courses and Enrolled Students ===")

    with Session(engine) as session:
        courses = session.scalars(
            select(Course)
        ).all()

        for course in courses:
            print(f"\n{course.title}")

            for student in course.students:
                print(f"  - {student.name}")

    print()

    # Demo 4
    print("=== Students and Their Courses ===")

    with Session(engine) as session:
        students = session.scalars(
            select(Student)
        ).all()

        for student in students:
            print(f"\n{student.name}")

            for course in student.courses:
                print(f"  - {course.title}")

    print()

    # Demo 5
    print("=== Courses With More Than 3 Students ===")

    with Session(engine) as session:
        courses = session.scalars(
            select(Course)
        ).all()

        for course in courses:
            if len(course.students) > 3:
                print(
                    f"{course.title}: "
                    f"{len(course.students)} students"
                )