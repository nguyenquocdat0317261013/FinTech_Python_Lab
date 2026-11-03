# ===== HÀM TÍNH TRẢ GÓP (EMI) =====
def tinh_emi(so_tien_vay, lai_suat_nam, so_thang):
    # (12%/năm -> 1%/tháng)
    lai_suat_thang = lai_suat_nam / 12

    # n là số kỳ trả góp (mỗi tháng là 1 kỳ)
    n = so_thang

    # Tính (1 + r)^n 
    he_so = (1 + lai_suat_thang) ** n

    # Công thức EMI
    emi = so_tien_vay * lai_suat_thang * he_so / (he_so - 1)

    # Tổng lãi = (tiền trả mỗi tháng x số tháng) - tiền gốc đã vay
    tong_lai = emi * n - so_tien_vay

    # Trả về 2 giá trị 
    return emi, tong_lai


# ===== DỮ LIỆU ĐẦU VÀO =====
so_tien_vay = 1_000_000_000   # vay 1 tỷ đồng (dấu _ chỉ để dễ đọc số)
lai_suat_nam = 0.12           # lãi suất 12%/năm
so_thang = 12                 # thời hạn vay 12 tháng

tien_moi_thang, tong_tien_lai = tinh_emi(so_tien_vay, lai_suat_nam, so_thang)

# ===== IN KẾT QUẢ RA MÀN HÌNH =====
print(f"Vay {so_tien_vay:,.0f} VNĐ, lãi {lai_suat_nam * 100:.0f}%/năm, thời hạn {so_thang} tháng.")
print(f"Trả mỗi tháng: {tien_moi_thang:,.0f} VNĐ | Tổng lãi phải trả: {tong_tien_lai:,.0f} VNĐ")
