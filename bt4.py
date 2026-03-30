import numpy as np

# Dữ liệu kho hàng
stock = np.array([35, 8, 12, 5, 40, 18, 7, 22, 9, 15])
min_stock = np.array([20, 15, 15, 10, 25, 20, 12, 18, 12, 15])
price = np.array([30, 25, 28, 22, 35, 20, 18, 24, 19, 21])

# 1. Xác định thiếu hàng so với mức tối thiểu
shortage = np.maximum(min_stock - stock, 0)

# 2. Số lượng cần nhập
need_import = shortage.copy()

# 3. Chi phí nhập thêm cho hàng thiếu
cost = need_import * price

# 4. Tổng chi phí nhập hàng
total_cost = cost.sum()

# 5. Phân loại trạng thái mỗi mặt hàng
status = np.where(stock < min_stock, "Thiếu hàng", "Đủ hàng")

# 6. Tìm 3 mặt hàng thiếu nhiều nhất
top3_shortage = np.argsort(need_import)[::-1][:3]

# 7. Giới hạn số lượng nhập tối đa mỗi mặt hàng là 20
limited_need = np.clip(need_import, 0, 20)

# 8. Tính lại tổng chi phí sau giới hạn
limited_cost = (limited_need * price).sum()

# 9. Nhận xét ngắn gọn
if np.all(need_import == 0):
    comment = "Kho hiện đủ tất cả mặt hàng, không cần nhập thêm."
else:
    comment = "Một số mặt hàng còn thiếu, ưu tiên nhập top 3 thiếu nhất trước."

# In kết quả
print("stock:", stock)
print("min_stock:", min_stock)
print("price:", price)
print("\n1) Thiếu so với tối thiểu:", shortage)
print("2) Số lượng cần nhập:", need_import)
print("3) Chi phí nhập thêm từng mặt hàng:", cost)
print("4) Tổng chi phí nhập hàng:", total_cost)
print("5) Trạng thái từng mặt hàng:", status)
print("6) Top 3 thiếu nhất (chỉ số 0-based):", top3_shortage)
print("   Top 3 thiếu nhất (mặt hàng, thiếu):")
for i in top3_shortage:
    print(f"   - Mặt hàng {i+1}: thiếu {need_import[i]}, giá {price[i]}")
print("7) Số lượng cần nhập có giới hạn 20:", limited_need)
print("8) Tổng chi phí sau giới hạn:", limited_cost)
print("9) Nhận xét:", comment)
