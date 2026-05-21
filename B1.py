total_price = int(input("Hãy nhập tổng tiền thanh toán: "))
if total_price < 500_000:
    total_price_sale = total_price
elif total_price >= 500_000:
    total_price_sale = total_price*0.9

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {total_price - total_price_sale} VNĐ")
print(f"Tổng tiền khách phải trả: {total_price_sale} VNĐ")