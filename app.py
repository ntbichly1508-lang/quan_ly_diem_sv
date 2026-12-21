import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Qu?n lý di?m sinh viên", layout="wide")

# Tiêu d?
st.title("QU?N LÝ ÐI?M SINH VIÊN")

# D? li?u 10 sinh viên
data = {
    "Ho_ten": ["Nguy?n Th? Bích Ly",
 "Nguy?n Thanh Bình",
 "Tr?n Kim Chi",
 "Lê Quang Dung",
 "Nguy?n Thanh Hà",
 "Ðunh Ng?c Ki Lan",
 "Bùi Tr?n Cao Minh", 
"Bùi Công Nam", 
"Tr?n Minh Phúc", 
"Nguy?n Thùy Trang"],
    "Chuyen_can": [9.0, 7.5, 8.5, 6.0, 9.5, 8.0, 5.5, 7.0, 8.5, 9.0],
    "Giua_ky":    [8.0, 6.5, 8.0, 5.5, 9.0, 7.5, 5.0, 6.5, 8.0, 8.5],
    "Cuoi_ky":    [8.5, 7.0, 9.0, 4.5, 9.5, 7.0, 4.0, 6.0, 8.5, 9.0],
}
df = pd.DataFrame(data)

# Tính t?ng k?t
df["Tong_ket"] = (
    0.20 * df["Chuyen_can"]
    + 0.30 * df["Giua_ky"]
    + 0.50 * df["Cuoi_ky"]
).round(2)

# X?p lo?i
def xep_loai(diem):
    if diem >= 8.5:
        return "Gi?i"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Y?u"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Ð?i tên c?t hi?n th? cho d?p
df_display = df.rename(columns={
    "Ho_ten": "H? tên",
    "Chuyen_can": "Chuyên c?n",
    "Giua_ky": "Gi?a k?",
    "Cuoi_ky": "Cu?i k?",
    "Tong_ket": "T?ng k?t",
    "Xep_loai": "X?p lo?i",
})

# B?ng di?m
st.subheader("B?ng di?m l?p")
st.dataframe(df_display, use_container_width=True, hide_index=True)

# Th?ng kê
diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

st.subheader("Th?ng kê nhanh")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Ði?m TB l?p", f"{diem_tb:.2f}")
c2.metric("Cao nh?t", f"{sv_max['Ho_ten']} ({sv_max['Tong_ket']:.2f})")
c3.metric("Th?p nh?t", f"{sv_min['Ho_ten']} ({sv_min['Tong_ket']:.2f})")
c4.metric("S? SV d?t (= 5.0)", f"{so_dat}/{len(df)}")

# Selectbox ch?n sinh viên
st.subheader("Tra c?u chi ti?t sinh viên")
selected_name = st.selectbox("Ch?n sinh viên:", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == selected_name].iloc[0]

col_a, col_b, col_c, col_d, col_e = st.columns(5)
col_a.metric("Chuyên c?n", sv["Chuyen_can"])
col_b.metric("Gi?a k?", sv["Giua_ky"])
col_c.metric("Cu?i k?", sv["Cuoi_ky"])
col_d.metric("T?ng k?t", sv["Tong_ket"])
col_e.metric("X?p lo?i", sv["Xep_loai"])

# Bi?u d? c?t
st.subheader("Bi?u d? di?m t?ng k?t")
fig, ax = plt.subplots(figsize=(10, 4.5))
bars = ax.bar(df["Ho_ten"], df["Tong_ket"], color="#2E6B9E")
ax.set_title("Ði?m t?ng k?t c?a 10 sinh viên")
ax.set_xlabel("H? và tên")
ax.set_ylabel("Ði?m t?ng k?t")
ax.set_ylim(0, 10.5)
ax.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, h + 0.15, f"{h:.2f}", ha="center", va="bottom", fontsize=9)

st.pyplot(fig)

# Footer ch? nh?
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 30px;'>"
    "Ngu?i t?o: Nguy?n Th? Bích Ly — MSSV: 051308007986"
    "</p>",
    unsafe_allow_html=True,
)