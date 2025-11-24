import courses_orm 
if __name__ == "__main__":
    
    courses_orm.create_db_and_tables()

    courses_orm.add_course("SQL Basics", 20)
    courses_orm.add_course("Python Intro", 30)
    courses_orm.add_course("Legacy System", 10, False)

    active = courses_orm.get_active_courses()
    print("Active course")
    for c in active:
        print(f"{c.id}: {c.name} ({c.hours} hours) active={c.is_active}")

    active2 = courses_orm.get_by_id(1)
    print("################")
    for c in active2:
        print(f"{c.id}: {c.name} ({c.hours} hours) active={c.is_active}")