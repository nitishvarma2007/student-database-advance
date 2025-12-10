from database import load_data, save_data

def add_student():
    data = load_data()

    print("\n--- Add Student ---")
    student_id = int(input("Enter ID: "))

    # Check duplicate ID
    for s in data:
        if s["id"] == student_id:
            print("Student with this ID already exists!")
            return

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    branch = input("Enter branch: ")

    new_student = {
        "id": student_id,
        "name": name,
        "age": age,
        "branch": branch
    }

    data.append(new_student)
    save_data(data)
    print("Student added successfully!")

def view_all_students():
    data = load_data()

    print("\n--- All Students ---")
    if not data:
        print("No students found.")
        return

    for s in data:
        print(f"ID: {s['id']}, Name: {s['name']}, Age: {s['age']}, Branch: {s['branch']}")

def search_student():
    data = load_data()

    print("\n--- Search Student ---")
    student_id = int(input("Enter ID to search: "))

    for s in data:
        if s["id"] == student_id:
            print(f"\nStudent found:")
            print(f"ID: {s['id']}")
            print(f"Name: {s['name']}")
            print(f"Age: {s['age']}")
            print(f"Branch: {s['branch']}")
            return

    print("Student not found!")

def delete_student():
    data = load_data()

    print("\n--- Delete Student ---")
    student_id = int(input("Enter ID to delete: "))

    for s in data:
        if s["id"] == student_id:
            data.remove(s)
            save_data(data)
            print("Student deleted successfully!")
            return

    print("Student not found!")

def update_student():
    data = load_data()

    print("\n--- Update Student ---")
    student_id = int(input("Enter ID to update: "))

    for s in data:
        if s["id"] == student_id:
            print("\nLeave blank if no change")

            new_name = input(f"Name ({s['name']}): ")
            new_age = input(f"Age ({s['age']}): ")
            new_branch = input(f"Branch ({s['branch']}): ")

            if new_name:
                s["name"] = new_name
            if new_age:
                s["age"] = int(new_age)
            if new_branch:
                s["branch"] = new_branch

            save_data(data)
            print("Student updated successfully!")
            return

    print("Student not found!")