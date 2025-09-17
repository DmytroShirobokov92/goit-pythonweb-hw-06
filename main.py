from database import create_tables, SessionLocal
from seed import seed_database
from my_select import *
from models import Student

def main():
    create_tables()

    session = SessionLocal()
    student_count = session.query(Student).count()
    session.close()

    if student_count == 0:
        print("The database is empty. Populating with test data...")
        seed_database()
    else:
        print(f"The database already contains {student_count} students.")

    print("\n=== Query Results ===")

    print("1. Five students with the highest average grade:")
    for student in select_1():
        print(f"  {student[0]}: {student[1]}")

    print(f"\n4. Average grade across the entire flow: {select_4()}")

    print("\n6. Students of the first group:")
    for student in select_6(1):
        print(f"  {student[0]}")

if __name__ == "__main__":
    main()