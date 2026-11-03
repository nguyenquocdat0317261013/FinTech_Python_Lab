# ===== HÀM CHẤM ĐIỂM TÍN DỤNG =====
def credit_score(income, credit_history_years, has_bad_debt=False):
    if has_bad_debt:
        return "Reject"
    if income < 10_000_000 or credit_history_years < 1:
        return "High Risk"
    if income >= 20_000_000 and credit_history_years >= 3:
        return "VIP"
    return "Standard"


# ===== SỬ DỤNG DỮ LIỆU CỦA CIC =====
# key = số CCCD, value = True nếu có nợ xấu, False nếu không
du_lieu_cic = {
    "079111111111": True,    # người này có nợ xấu
    "079222222222": False,   # người này sạch nợ
}

# ===== NHẬP DỮ LIỆU =====
cccd = input("Nhập số CCCD: ").strip()
income = float(input("Nhập thu nhập hàng tháng (VNĐ): "))
credit_history_years = float(input("Nhập số năm lịch sử tín dụng: "))

# ===== TRA CỨU NỢ XẤU, KHÔNG HỎI NGƯỜI DÙNG =====
# Không có dữ liệu thì mặc định False
has_bad_debt = du_lieu_cic.get(cccd, False)

# ===== GỌI HÀM VÀ IN KẾT QUẢ =====
ket_qua = credit_score(income, credit_history_years, has_bad_debt)

print("-" * 40)
print(f"CCCD: {cccd}")
print(f"Kết quả xếp hạng: {ket_qua}")
if has_bad_debt:
    print("Lý do: dữ liệu CIC ghi nhận hồ sơ có nợ xấu.")
