from sqlalchemy.orm import sessionmaker
from sqlalchemy import func, desc, and_, cast, Numeric
from database import engine
from models import Student, Teacher, Subject, Grade, Group

Session = sessionmaker(bind=engine)

def select_1():
    """Find 5 students with the highest average grade across all subjects."""
    session = Session()
    result = session.query(
        Student.fullname,
        func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')
    ).select_from(Student).join(Grade).group_by(Student.id).order_by(desc('avg_grade')).limit(5).all()
    session.close()
    return result

def select_2(subject_id):
    """Find the student with the highest average grade in a specific subject."""
    session = Session()
    result = session.query(
        Student.fullname,
        func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')
    ).select_from(Student).join(Grade).filter(Grade.subject_id == subject_id).group_by(Student.id).order_by(desc('avg_grade')).first()
    session.close()
    return result

def select_3(subject_id):
    """Find the average grade in groups for a specific subject."""
    session = Session()
    result = session.query(
        Group.name,
        func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')
    ).select_from(Grade).join(Student).join(Group).filter(Grade.subject_id == subject_id).group_by(Group.id).all()
    session.close()
    return result

def select_4():
    """Find the average grade across the entire grade table."""
    session = Session()
    result = session.query(func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')).scalar()
    session.close()
    return result

def select_5(teacher_id):
    """Find which courses a specific teacher teaches."""
    session = Session()
    result = session.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()
    session.close()
    return result

def select_6(group_id):
    """Find the list of students in a specific group."""
    session = Session()
    result = session.query(Student.fullname).filter(Student.group_id == group_id).all()
    session.close()
    return result

def select_7(group_id, subject_id):
    """Find the grades of students in a specific group for a specific subject."""
    session = Session()
    result = session.query(
        Student.fullname,
        Grade.grade,
        Grade.grade_date
    ).select_from(Grade).join(Student).filter(
        and_(Student.group_id == group_id, Grade.subject_id == subject_id)
    ).all()
    session.close()
    return result

def select_8(teacher_id):
    """Find the average grade given by a specific teacher in their subjects."""
    session = Session()
    result = session.query(
        func.round(cast(func.avg(Grade.grade), Numeric), 2).label('avg_grade')
    ).select_from(Grade).join(Subject).filter(Subject.teacher_id == teacher_id).scalar()
    session.close()
    return result

def select_9(student_id):
    """Find the list of courses attended by a specific student."""
    session = Session()
    result = session.query(Subject.name).select_from(Grade).join(Subject).filter(Grade.student_id == student_id).distinct().all()
    session.close()
    return result

def select_10(student_id, teacher_id):
    """List of courses taught by a specific teacher to a specific student."""
    session = Session()
    result = session.query(Subject.name).select_from(Grade).join(Subject).filter(
        and_(Grade.student_id == student_id, Subject.teacher_id == teacher_id)
    ).distinct().all()
    session.close()
    return result

if __name__ == "__main__":
    print("1. Five students with the highest average grade:")
    print(select_1())

    print("\n4. Average grade across the entire flow:")
    print(select_4())
