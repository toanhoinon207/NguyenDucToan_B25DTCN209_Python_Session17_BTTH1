raw_logs = []
processed_logs = []

def clean_logs(log_text):
    """
Làm sạch dữ liệu log:
- Xóa ký tự ! @ # $
- Tách thành danh sách bằng dấu ;"""
    remove_chars = "!@#$"
    trans_table = str.maketrans("", "", remove_chars)
    cleaned_text = log_text.translate(trans_table)
    logs = [log.strip() for log in cleaned_text.split(";") if log.strip()]
    return logs

def filter_danger_logs():
    """
Lọc các log chứa ERROR hoặc CRITICAL bằng List Comprehension"""
    global processed_logs
    processed_logs = [
        log
        for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]
    return processed_logs


def mask_ip_logs():
    """
Mã hóa 2 dải số cuối của địa chỉ IP
Ví dụ:
192.168.1.1 -> 192.168.*.*"""
    masked_logs = []
    for log in processed_logs:
        words = log.split()
        for i in range(len(words)):
            if "." in words[i]:
                ip_parts = words[i].split(".")
                if len(ip_parts) == 4:
                    words[i] = ".".join(ip_parts[:2] + ["*", "*"])
        masked_logs.append(" ".join(words))
    return masked_logs


while True:
    print("""
============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
=================================================""")
    try: 
        choice = int(input("Chọn chức năng (1-4): "))
        if choice == 1:
            print("\n--- NẠP DỮ LIỆU LOG ---")
            log_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
            raw_logs = clean_logs(log_input)
            print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")
        elif choice == 2:
            print("\n--- LỌC CẢNH BÁO ---")
            if len(raw_logs) == 0:
                print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                continue
            result = filter_danger_logs()
            print(f"Tìm thấy {len(result)} cảnh báo nguy hiểm:")
            for log in result:
                print(f"- {log}")
        elif choice == 3:
            print("\n--- MÃ HÓA IP ---")
            if len(raw_logs) == 0:
                print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                continue
            masked_logs = mask_ip_logs()
            print("Báo cáo log an toàn:")
            if len(masked_logs) == 0:
                print("Không có log nguy hiểm để hiển thị.")
            else:
                for index, log in enumerate(masked_logs, start=1):
                    print(f"{index}. {log}")
        elif choice == 4:
            print("Hệ thống đã đóng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 4.")
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 4.")