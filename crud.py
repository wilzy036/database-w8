from sqlalchemy.orm import Session
import models, schemas
from sqlalchemy.exc import IntegrityError

# Students
def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.dict())
    db.add(db_student)
    try:
        db.commit()
        db.refresh(db_student)
    except IntegrityError:
        db.rollback()
        raise
    return db_student

def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()

def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def update_student(db: Session, student_id: int, student: schemas.StudentUpdate):
    db_student = get_student(db, student_id)
    if not db_student:
        return None
    for k, v in student.dict(exclude_unset=True).items():
        setattr(db_student, k, v)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int):
    db_student = get_student(db, student_id)
    if not db_student:
        return False
    db.delete(db_student)
    db.commit()
    return True

# Courses
def create_course(db: Session, course: schemas.CourseCreate):
    db_course = models.Course(**course.dict())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

def get_courses(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Course).offset(skip).limit(limit).all()

def get_course(db: Session, course_id: int):
    return db.query(models.Course).filter(models.Course.id == course_id).first()

def update_course(db: Session, course_id: int, course: schemas.CourseUpdate):
    db_course = get_course(db, course_id)
    if not db_course:
        return None
    for k, v in course.dict(exclude_unset=True).items():
        setattr(db_course, k, v)
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

def delete_course(db: Session, course_id: int):
    db_course = get_course(db, course_id)
    if not db_course:
        return False
    db.delete(db_course)
    db.commit()
    return True

# Enrollments
def enroll_student(db: Session, student_id: int, course_id: int):
    student = get_student(db, student_id)
    course = get_course(db, course_id)
    if not student or not course:
        return False
    if course in student.courses:
        return False
    student.courses.append(course)
    db.add(student)
    db.commit()
    return True

def unenroll_student(db: Session, student_id: int, course_id: int):
    student = get_student(db, student_id)
    course = get_course(db, course_id)
    if not student or not course:
        return False
    if course not in student.courses:
        return False
    student.courses.remove(course)
    db.add(student)
    db.commit()
    return True
