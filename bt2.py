import numpy as np

# 1) Tạo ma trận chuyên cần
attendance = np.array([
    [1,1,1,1,1,1,1,1],
    [1,1,0,1,1,0,1,1],
    [1,0,0,1,1,1,0,1],
    [1,1,1,1,0,1,1,1],
    [0,1,1,0,1,1,1,0],
    [1,1,1,1,1,1,0,1],
    [1,0,1,0,1,0,1,0],
    [1,1,1,1,1,1,1,0],
    [0,0,1,1,0,1,1,1],
    [1,1,1,0,1,1,1,1],
    [1,1,0,0,1,0,1,1],
    [1,1,1,1,1,0,1,1]
])

# 1. Tổng số buổi đi học của từng sinh viên
present_count = attendance.sum(axis=1)
print("Số buổi có mặt của từng sinh viên:")
print(present_count)

# 2. Tính tỉ lệ chuyên cần theo phần trăm
rate = present_count / attendance.shape[1] * 100
print("\nTỉ lệ chuyên cần (%):")
print(rate)

# 3. Xác định sinh viên bị cảnh báo nếu tỉ lệ chuyên cần dưới 75%
warning_idx = np.where(rate < 75)[0]
print("\nSinh viên bị cảnh báo (chuyên cần < 75%):")
print(warning_idx + 1)

# 4. Tìm buổi học có số lượng vắng nhiều nhất
absent_count_by_session = (attendance == 0).sum(axis=0)
worst_session = np.argmax(absent_count_by_session)
print("\nSố sinh viên vắng theo từng buổi:")
print(absent_count_by_session)
print("Buổi có số lượng vắng nhiều nhất: Buổi", worst_session + 1)

# 5. Tìm những sinh viên đi học đầy đủ cả 8 buổi
full_attendance = np.where(np.all(attendance == 1, axis=1))[0]
print("\nSinh viên đi học đầy đủ 8 buổi:")
print(full_attendance + 1)

# 6. Phát hiện sinh viên có từ 2 buổi vắng liên tiếp trở lên
two_absent_in_row = np.where(
    np.any((attendance[:, :-1] == 0) & (attendance[:, 1:] == 0), axis=1)
)[0]
print("\nSinh viên có 2 buổi vắng liên tiếp trở lên:")
print(two_absent_in_row + 1)

# 7. Nhận xét ngắn về ý thức học tập của lớp
avg_rate = rate.mean()
print("\nTỉ lệ chuyên cần trung bình của lớp:", avg_rate)