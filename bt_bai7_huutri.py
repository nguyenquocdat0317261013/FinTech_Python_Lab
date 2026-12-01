import datetime
import math
import random

# 1: Nhập số tiền và số năm
von = float(input("Nhập số vốn ban đầu (VNĐ): "))
so_nam = int(input("Nhập số năm nghỉ hưu: "))

# 2: Tính ngày hiện tại và ngày đáo hạn
hom_nay = datetime.datetime.now()
ngay_dao_han = hom_nay.replace(year=hom_nay.year + so_nam)

# 3: Chạy thử 10 kịch bản
# Tạo 2 biến để giữ số tiền nhỏ nhất và lớn nhất
nho_nhat = 0
lon_nhat = 0

for lan_thu in range(1, 11):  # Chạy từ lần 1 đến lần 10
    tien = von  # Mỗi lần thử mới thì reset tiền về vốn ban đầu

    # Tính tiền sau từng năm
    for nam in range(so_nam):
        lai_suat = random.uniform(-0.02, 0.12)  # Lãi ngẫu nhiên -2% đến +12%
        tien = tien * math.pow(1 + lai_suat, 1)  # Tiền năm sau = Tiền năm trước * (1 + lãi)

    # So sánh để tìm số nhỏ nhất và lớn nhất
    if lan_thu == 1:
        # Lần đầu tiên thì số này vừa là nhỏ nhất, vừa là lớn nhất
        nho_nhat = tien
        lon_nhat = tien
    else:
        if tien < nho_nhat:  # Nếu tìm thấy số nhỏ hơn -> cập nhật nho_nhat
            nho_nhat = tien
        if tien > lon_nhat:  # Nếu tìm thấy số lớn hơn -> cập nhật lon_nhat
            lon_nhat = tien

# 4: In kết quả ra màn hình
print("\n=== BIÊN LAI BÁO CÁO ===")
print("Ngày lập kế hoạch:", hom_nay.strftime("%d/%m/%Y %H:%M:%S"))
print("Ngày đáo hạn     :", ngay_dao_han.strftime("%d/%m/%Y"))
print(f"Tài sản thấp nhất: {round(nho_nhat):,} VNĐ")
print(f"Tài sản cao nhất : {round(lon_nhat):,} VNĐ")
