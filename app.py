import pandas as pd
import matplotlib.pyplot as plt

# 1. Khởi tạo dữ liệu bảng điểm
tieude = ["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ"]

sv1 = ["Khang", 8.0, 8.5, 8.0]
sv2 = ["Nhật", 9.0, 9.5, 9.5]
sv3 = ["Như", 7.0, 6.0, 6.5]
sv4 = ["Ngọc", 9.0, 9.0, 9.5]
sv5 = ["Hằng", 8.0, 7.0, 7.0]
sv6 = ["Viên", 6.0, 6.0, 5.5]
sv7 = ["Nhi", 9.0, 8.5, 8.5]
sv8 = ["Khuyên", 7.0, 6.5, 7.0]
sv9 = ["Thúy", 8.0, 7.0, 7.5]
sv10 = ["Kiều", 9.5, 9.0, 9.5]

ds = [sv1, sv2, sv3, sv4, sv5, sv6, sv7, sv8, sv9, sv10]
df = pd.DataFrame(ds, columns=tieude)

print("Bảng điểm ban đầu:")
print(df)

# 2. Tính điểm tổng kết
ds_tong_ket = []

for sv in ds:
    cc = sv[1]
    gk = sv[2]
    ck = sv[3]
    tong_ket = (2 * cc + 3 * gk + 5 * ck) / 10
    tong_ket = round(tong_ket, 2)
    ds_tong_ket.append(tong_ket)

df["Tong_ket"] = ds_tong_ket

print("\nBảng điểm sau khi tính tổng kết:")
print(df)

# 3. Xếp loại sinh viên
ds_xep_loai = []

for diem in ds_tong_ket:
    if diem >= 8.5:
        loai = "Giỏi"
    elif diem >= 7.0:
        loai = "Khá"
    elif diem >= 5.0:
        loai = "Trung bình"
    else:
        loai = "Yếu"
    ds_xep_loai.append(loai)

df["Xep_loai"] = ds_xep_loai

print("\nBảng điểm sau khi xếp loại:")
print(df)

# 4. Thống kê kết quả lớp học
tong_diem_lop = 0
so_sv_dat = 0

ten_cao_nhat = ds[0][0]
diem_cao_nhat = ds_tong_ket[0]

ten_thap_nhat = ds[0][0]
diem_thap_nhat = ds_tong_ket[0]

for i in range(len(ds)):
    ten = ds[i][0]
    diem = ds_tong_ket[i]

    tong_diem_lop = tong_diem_lop + diem

    if diem >= 5:
        so_sv_dat = so_sv_dat + 1

    if diem > diem_cao_nhat:
        diem_cao_nhat = diem
        ten_cao_nhat = ten

    if diem < diem_thap_nhat:
        diem_thap_nhat = diem
        ten_thap_nhat = ten

diem_tb_lop = round(tong_diem_lop / len(ds), 2)

print("\nThống kê lớp học:")
print(f"Điểm tổng kết trung bình của lớp: {diem_tb_lop}")
print(f"Sinh viên cao điểm nhất: {ten_cao_nhat} ({diem_cao_nhat} điểm)")
print(f"Sinh viên thấp điểm nhất: {ten_thap_nhat} ({diem_thap_nhat} điểm)")
print(f"Số sinh viên đạt (điểm >= 5): {so_sv_dat}/{len(ds)}")

# 5. Vẽ biểu đồ điểm tổng kết
ds_ten = []
for sv in ds:
    ds_ten.append(sv[0])

plt.figure(figsize=(8, 5))
plt.barh(ds_ten, ds_tong_ket, color="#5B9BF8")
plt.gca().invert_yaxis()
plt.xlim(0, 10.6)
plt.xticks([0, 2.5, 5, 7.5, 10])
plt.title("Biểu đồ điểm tổng kết của 10 sinh viên")
plt.xlabel("Điểm tổng kết")
plt.ylabel("Sinh viên")
plt.grid(axis="x", alpha=0.3)

for i in range(len(ds_ten)):
    plt.text(ds_tong_ket[i] + 0.1, i, ds_tong_ket[i], va="center")

plt.tight_layout()
plt.show()

# 6. Thông tin người thực hiện
print("\n" + "-" * 55)
print("Người thực hiện: Đoàn Quốc Nhật - MSSV: 051208002858")