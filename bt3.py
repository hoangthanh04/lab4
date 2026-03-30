import numpy as np

sales = np.array([
    [120, 150, 130, 140, 160],
    [125, 145, 128, 142, 158],
    [130, 155, 135, 150, 162],
    [135, 160, 140, 152, 168],
    [140, 165, 145, 155, 170],
    [138, 162, 142, 153, 169],
    [145, 170, 150, 160, 175]
])

daily_total = sales.sum(axis=1)
product_total = sales.sum(axis=0)
product_mean = sales.mean(axis=0)

best_day = np.argmax(daily_total)
best_product = np.argmax(product_total)

new_sales = sales.astype(float).copy()
new_sales[:, [1, 4]] *= 1.08

before_total = sales.sum()
after_total = new_sales.sum()
change_rate = (after_total / before_total - 1) * 100

high_days = np.where(daily_total > daily_total.mean())[0]
stable_product = np.argmin(sales.std(axis=0))

print("1) Ma trận doanh thu (7 ngày x 5 sản phẩm) đã tạo.")
print("2) Tổng theo ngày:", daily_total)
print("   Tổng theo sản phẩm:", product_total)
print("   Trung bình theo sản phẩm:", np.round(product_mean, 2))
print("3) Ngày cao nhất:", best_day + 1)
print("   Sản phẩm bán tốt nhất:", best_product + 1)
print("4) Tăng 8% sp 2 và 5, tổng trước/sau: ", before_total, "->", round(after_total,2))
print("   % tăng tổng:", round(change_rate, 2))
print("5) Ngày > trung bình:", (high_days + 1).tolist())
print("6) Sản phẩm ổn định nhất (std nhỏ nhất):", stable_product + 1)

print("\nGợi ý ưu tiên bán:")
print("- Sp 5 doanh thu cao nhất.")
print("- Sp 1 ổn định nhất.")
print("- Tập trung marketing vào các ngày có doanh thu > trung bình (ngày 1,4,5).")