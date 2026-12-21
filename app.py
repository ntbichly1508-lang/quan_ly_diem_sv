import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cau hinh trang web
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="🎓",
    layout="wide"
)

# Du lieu sinh vien
data = {
    "Ho_ten": ["Nguyễn Thị Bích Ly",
               "Nguyễn Thanh Bình",
               "Trần Kim Chi",
               "Lê Quang Dũng",
               "Nguyễn Thanh Hà",
               "Đinh Ngọc Ki Lan",
               "Bùi Trần Cao Minh", 
               "Bùi Công Nam", 
               "Trần Minh Phúc",
               "Nguyễn Thùy Trang"],
    "Chuyen_can": [8, 9, 7, 8.5, 8, 7, 9, 8, 7.5, 9],
    "Giua_ky": [7, 8, 8.5, 9, 7.5, 8, 9, 7, 8, 9],
    "Cuoi_ky": [8, 8.5, 7, 9.5, 8, 6.5, 9, 8, 7.5, 9.5]
}

df = pd.DataFrame(data)

# Tinh diem tong ket
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)

# Ham xep loai
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Tieu de
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm sinh viên bằng Python.")

# Hien thi bang diem
st.subheader("1. BẢNG ĐIỂM SINH VIÊN")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# Thong ke
st.subheader("2. THỐNG KÊ KẾT QUẢ")

diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2 = st.columns(2)

with col1:
    st.metric("Điểm trung bình lớp", round(diem_tb, 2))
    st.write("Sinh viên điểm cao nhất:",
             sv_max["Ho_ten"], "-", sv_max["Tong_ket"])

with col2:
    st.metric("Số sinh viên đạt", int(so_sv_dat))
    st.write("Sinh viên điểm thấp nhất:",
             sv_min["Ho_ten"], "-", sv_min["Tong_ket"])

# Chon sinh vien
st.subheader("3. TRA CỨU ĐIỂM SINH VIÊN")

ten_sv = st.selectbox(
    "Chọn một sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# Bieu do
st.subheader("4. BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df["Ho_ten"], df["Tong_ket"])

ax.set_title("DIEM TONG KET CUA 10 SINH VIEN")
ax.set_xlabel("Ho ten sinh vien")
ax.set_ylabel("Diem tong ket")
ax.set_ylim(0, 10)

st.pyplot(fig)

# Thong tin nguoi thuc hien
st.markdown("---")
st.caption("Người thực hiện: [Nguyễn Thị Bích Ly]")
st.caption("MSSV: [051308007986]")