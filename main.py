# --- HÀM PHỤ TRỢ (HELPER FUNCTION) ---
def find_patient_index(patients, er_id):
    """
    Tìm vị trí của bệnh nhân trong danh sách dựa vào mã ER.
    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    # Chuẩn hóa mã ER cần tìm (viết hoa, bỏ khoảng trắng)
    target_id = er_id.strip().upper()
    
    for i in range(len(patients)):
        # Tách chuỗi của từng bệnh nhân để lấy mã ER (phần tử đầu tiên)
        current_id = patients[i].split('|')[0]
        
        if current_id == target_id:
            return i  # Trả về vị trí nếu trùng khớp
            
    return -1 # Không tìm thấy


# --- CHỨC NĂNG 5: XUẤT VIỆN / CHUYỂN KHOA ---
def discharge_patient(patients):
    print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")
    
    # 1. Nhập và bẫy lỗi mã rỗng
    er_id_input = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip()
    if not er_id_input:
        print("Mã ER không được để trống!")
        return

    # 2. Tìm vị trí bệnh nhân
    index = find_patient_index(patients, er_id_input)

    # 3. Xử lý xóa hồ sơ
    if index != -1:
        # Lấy thông tin bệnh nhân trước khi xóa để in thông báo
        patient_record = patients[index]
        
        # Tách chuỗi bằng '|' để lấy tên (index 1)
        patient_name = patient_record.split('|')[1]
        
        # Xóa hồ sơ khỏi danh sách
        patients.pop(index)
        
        print(f"Đã chuyển khoa thành công cho bệnh nhân {patient_name}!")
    else:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")