# Phân tích lỗi:
# Chương trình không bị lỗi cú pháp nên vẫn chạy bình thường.
# Tuy nhiên hệ thống bị lỗi logic do sắp xếp điều kiện sai thứ tự.
#
# Ví dụ:
# if heart_rate > 100
# được đặt trước:
# elif heart_rate > 120
#
# Khi bệnh nhân có nhịp tim = 135:
# - Điều kiện >100 đúng trước
# - Python lập tức xếp loại YELLOW
# - Sau đó bỏ qua các elif phía dưới
# - Vì vậy mức RED không được kiểm tra
#
# Đây là lỗi "luồng thực thi từ trên xuống dưới"
# trong cấu trúc if-elif-else.

print("--- EMERGENCY TRIAGE SYSTEM ---");
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# he thong phan loai uu tien
if heart_rate > 120 :
    print("Priority: Red - Critical condition! Immediate action required.")
elif heart_rate  > 100 :
    print("Priority: Yellow - Abnormal. Monitor closely.")
elif heart_rate < 60 :
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else :
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.");