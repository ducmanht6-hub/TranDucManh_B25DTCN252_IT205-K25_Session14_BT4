student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002", 
        "name": "Trần Thị B", 
        "math": 4.0, 
        "physics": 5.5, 
        "chemistry": 5.0
    },
    {
        "student_id": "SV003", 
        "name": "Lê Văn C", 
        "math": 9.5, 
        "physics": 9.0, 
        "chemistry": 8.5
    }
]

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

"""Chức năng 1:"""
def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, s in enumerate(records, 1):
        avg = calculate_average(s)
        
        if avg >= 8.0:
            rank = "Giỏi"
        elif avg >= 6.5:
            rank = "Khá"
        elif avg >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu"
            
        print(f"{i}. [{s['student_id']}] {s['name']} | Toán: {s['math']:.1f} | Lý: {s['physics']:.1f} | Hóa: {s['chemistry']:.1f} | ĐTB: {avg:.2f} - {rank}")
    print("---------------------------")

"""Chức năng 2:"""
def update_student_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()

    target_student = None
    for s in records:
        if s["student_id"] == student_id:
            target_student = s
            break
            
    if not target_student:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return

    subject_choice = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ").strip()
    subject_map = {"1": ("math", "Toán"), "2": ("physics", "Lý"), "3": ("chemistry", "Hóa")}
    
    if subject_choice not in subject_map:
        print("Lựa chọn môn học không hợp lệ!")
        return
        
    subject_key, subject_name = subject_map[subject_choice]

    while True:
        try:
            new_score = float(input("Nhập điểm mới: "))
            if 0 <= new_score <= 10:
                break
            else:
                print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("Lỗi: Vui lòng nhập một số hợp lệ!")
            
    target_student[subject_key] = new_score
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{target_student['name']}' thành {new_score:.1f}.")

"""Chức năng 3:"""
def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    total_students = len(records)
    pass_count = 0
    fail_count = 0
    
    for s in records:
        if calculate_average(s) >= 5.0:
            pass_count += 1
        else:
            fail_count += 1
            
    pass_percent = (pass_count / total_students) * 100
    fail_percent = (fail_count / total_students) * 100
    
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {pass_count} sinh viên (Chiếm {pass_percent:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {fail_count} sinh viên (Chiếm {fail_percent:.2f}%)")
    print("----------------------")

"""Chức năng 4:"""
def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    best_student = None
    max_avg = -1.0
    
    for s in records:
        avg = calculate_average(s)
        if avg > max_avg:
            max_avg = avg
            best_student = s
            
    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {best_student['name']} (Mã: {best_student['student_id']})")
    print(f" Điểm Trung Bình: {max_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")

def main(): 
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_grades(student_records)
        elif choice == '2':
            update_student_score(student_records)
        elif choice == '3':
            generate_report(student_records)
        elif choice == '4':
            find_valedictorian(student_records)
        elif choice == '5':
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")

if __name__ == "__main__":
    main()