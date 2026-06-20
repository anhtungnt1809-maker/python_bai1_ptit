def show_menu():
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Thêm sinh viên")
    print("2. Hiển thị danh sách")
    print("3. Tìm sinh viên theo mã")
    print("4. Cập nhật điểm")
    print("5. Xóa sinh viên")
    print("6. Sắp xếp theo điểm tăng dần")
    print("7. Tính điểm trung bình")
    print("0. Thoát")

def add_student(students):
    while True:
        student_id = input("Nhập mã sinh viên: ").strip()
        if not student_id:
            print("Mã sinh viên không được để trống.")
            continue
        if find_student(students, student_id):
            print("Mã sinh viên đã tồn tại.")
            continue
        break

    while True:
        name = input("Nhập tên sinh viên: ").strip()
        if not name:
            print("Tên sinh viên không được để trống.")
            continue
        break

    while True:
        try:
            score_input = input("Nhập điểm: ").strip()
            score = float(score_input)
            if score < 0 or score > 10:
                raise ValueError("Điểm phải từ 0 đến 10")
            break
        except ValueError as e:
            if "từ 0 đến 10" in str(e):
                print(e)
            else:
                print("Điểm không hợp lệ")

    students.append({
        "id": student_id,
        "name": name,
        "score": score
    })
    print("Thêm sinh viên thành công.")

def display_students(students):
    if not students:
        print("Danh sách trống.")
        return
    for student in students:
        print(f"{student['id']} - {student['name']} - {student['score']}")

def find_student(students, student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None

def update_score(students):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip()
    student = find_student(students, student_id)
    if not student:
        print("Không tìm thấy sinh viên.")
        return

    while True:
        try:
            score_input = input("Nhập điểm mới: ").strip()
            new_score = float(score_input)
            if new_score < 0 or new_score > 10:
                raise ValueError("Điểm phải từ 0 đến 10")
            student["score"] = new_score
            print("Cập nhật điểm thành công.")
            break
        except ValueError as e:
            if "từ 0 đến 10" in str(e):
                print(e)
            else:
                print("Điểm không hợp lệ")

def delete_student(students):
    student_id = input("Nhập mã sinh viên cần xóa: ").strip()
    student = find_student(students, student_id)
    if student:
        students.remove(student)
        print("Xóa sinh viên thành công.")
    else:
        print("Không tìm thấy sinh viên.")

def sort_students(students):
    if not students:
        print("Danh sách trống.")
        return
    students.sort(key=lambda x: x["score"])
    print("Đã sắp xếp danh sách sinh viên theo điểm tăng dần.")

def calculate_average(students):
    if not students:
        return 0.0
    total_score = sum(student["score"] for student in students)
    return total_score / len(students)

def main_student():
    students = []
    while True:
        show_menu()
        choice = input("Chọn chức năng (0-7): ").strip()
        
        if choice == '1':
            add_student(students)
        elif choice == '2':
            display_students(students)
        elif choice == '3':
            student_id = input("Nhập mã sinh viên cần tìm: ").strip()
            student = find_student(students, student_id)
            if student:
                print(f"{student['id']} - {student['name']} - {student['score']}")
            else:
                print("Không tìm thấy sinh viên.")
        elif choice == '4':
            update_score(students)
        elif choice == '5':
            delete_student(students)
        elif choice == '6':
            sort_students(students)
            display_students(students)
        elif choice == '7':
            avg = calculate_average(students)
            print(f"Điểm trung bình của lớp: {avg:.2f}")
        elif choice == '0':
            print("Thoát chương trình quản lý sinh viên.")
            break
        else:
            print("Lựa chọn không hợp lệ.")