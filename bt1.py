import numpy as np

# 1) Tạo ma trận điểm
scores = np.array([
    [8.0, 7.5, 8.5, 7.0],
    [6.5, 6.0, 7.0, 6.5],
    [9.0, 8.5, 9.0, 8.5],
    [5.0, 5.5, 6.0, 5.5],
    [7.5, 7.0, 8.0, 7.5],
    [4.5, 5.0, 5.5, 5.0],
    [8.5, 9.0, 8.0, 9.0],
    [6.0, 6.5, 6.0, 6.5],
    [7.0, 7.5, 7.0, 8.0],
    [9.5, 9.0, 9.5, 9.0]
])

print("Shape:", scores.shape)
print("ndim:", scores.ndim)
print("dtype:", scores.dtype)

# 2) Tính điểm tổng kết theo trọng số
weights = np.array([0.1, 0.2, 0.3, 0.4])
final_score = scores @ weights
print("\nĐiểm tổng kết:", final_score)

# 3) Xếp loại theo thang A, B, C, D
# Giả sử:
# A: >= 8.0
# B: >= 7.0 và < 8.0
# C: >= 5.0 và < 7.0
# D: < 5.0

grade = np.where(final_score >= 8, 'A',
         np.where(final_score >= 7, 'B',
         np.where(final_score >= 5, 'C', 'D')))
print("Xếp loại:", grade)

# 4) Tìm sinh viên có điểm tổng kết cao nhất và thấp nhất
max_idx = np.argmax(final_score)
min_idx = np.argmin(final_score)

print("\nSV điểm cao nhất: SV", max_idx + 1, "- điểm:", final_score[max_idx])
print("SV điểm thấp nhất: SV", min_idx + 1, "- điểm:", final_score[min_idx])

# 5) Lọc sinh viên có điểm tổng kết từ 7.0 trở lên
passed_idx = np.where(final_score >= 7.0)[0]
print("\nSV có điểm tổng kết >= 7.0:", passed_idx + 1)
print("Điểm tương ứng:", final_score[passed_idx])

# 6) Phát hiện sinh viên có ít nhất một thành phần điểm dưới 5.0
low_component = np.any(scores < 5.0, axis=1)
print("\nSV có ít nhất một cột điểm < 5.0:", np.where(low_component)[0] + 1)

# 7) Sắp xếp điểm tổng kết giảm dần và xác định top 3
rank_idx = np.argsort(final_score)[::-1]
top3 = rank_idx[:3]

print("\nThứ tự SV theo điểm giảm dần:", rank_idx + 1)
print("Top 3 SV:", top3 + 1)
print("Điểm top 3:", final_score[top3])

# 8) Chuẩn hóa cột điểm cuối kỳ theo Z-score
z_final_exam = (scores[:, 3] - scores[:, 3].mean()) / scores[:, 3].std()
print("\nZ-score cột cuối kỳ:", z_final_exam)
print("Mean cuối kỳ:", scores[:, 3].mean())
print("Std cuối kỳ:", scores[:, 3].std())