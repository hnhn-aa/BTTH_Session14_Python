grade_book = [
    {
        "id": "SV01",
        "name": "Nguyễn Văn A",
        "info": (8.5, 7.0)
    },
    {
        "id": "SV02",
        "name": "Trần Thị B",
        "info": (6.0, 9.0)
    }
]

def display_grades(book):
    if not book:
        print("Danh sách học viên trống!")
        return
    print("--- DANH SÁCH HỌC VIÊN ---")
    for index, student in enumerate(book):
        math, english = student["info"]
        print(f"{index+1}. Mã: {student['id']} | Tên: {student['name']} | Toán: {math} | Anh: {english}")

def find_student_by_id(book, sv_id):
    for index, student in enumerate(book):
        if student["id"] == sv_id:
            return index
    return None

def validate_score(score_input):
    if score_input < 0 or score_input > 10:
        return False
    return True

def add_student(book):
    input_id = input("Nhập vào mã học sinh: ").strip().upper()

    if find_student_by_id(book, input_id) != None:
        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        return
    
    input_name = input("Nhập vào tên học sinh: ").strip().title()
    input_math = float(input("Nhập vào điểm Toán: "))
    input_english = float(input("Nhập điểm Anh: "))

    if not validate_score(input_math) or not validate_score(input_english):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10 và yêu cầu nhập lại.")
        return
    
    new_student = {
        "id": input_id,
        "name": input_name,
        "info": (input_math, input_english)
    }

    book.append(new_student)
    print("Thêm học viên thành công!")

def update_scores(book):
    input_id = input("Nhập vào mã học sinh: ").strip().upper()
    index = find_student_by_id(book, input_id)

    if index == None:
        print(f"Không tìm thấy học viên mang mã {input_id}!")
        return
    
    input_math = float(input("Nhập vào điểm Toán: "))
    input_english = float(input("Nhập điểm Anh: "))

    if not validate_score(input_math) or not validate_score(input_english):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10 và yêu cầu nhập lại.")
        return
    
    book[index]["info"] = (input_math, input_english)
    print("Cập nhật điểm thành công!")

def delete_student(book):
    input_id = input("Nhập vào mã học sinh cần xóa: ").strip().upper()
    index = find_student_by_id(book, input_id)

    if index == None:
        print(f"Không tìm thấy học viên mang mã {input_id} để xóa!")
        return

    book.pop(index)
    print(f"Xóa học viên {input_id} thành công!")

def evaluate_students(book):
    if not book:
        print("Danh sách học viên trống!")
        return
    print("--- ĐÁNH GIÁ HỌC LỰC ---")
    for student in book:
        math, english = student["info"]
        average = (math + english) / 2
        if average >= 8:
            evaluate = "Giỏi"
        elif average >= 6.5:
            evaluate = "Khá"
        elif average >= 5:
            evaluate = "Trung bình"
        else:
            evaluate = "Yếu"
        print(f"Mã: {student['id']} | Tên: {student['name']} | ĐTB: {average:.2f} | Xếp loại: {evaluate}")

while True:
    choice = input("""===== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Xóa hồ sơ học sinh
5. Đánh giá học lực của toàn bộ học viên
6. Thoát chương trình
Lựa chọn chức năng: """).strip()
    
    match choice:
        case "1":
            display_grades(grade_book)
        case "2":
            add_student(grade_book)
        case "3":
            update_scores(grade_book)
        case "4":
            delete_student(grade_book)
        case "5":
            evaluate_students(grade_book)
        case "6":
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!\n")
