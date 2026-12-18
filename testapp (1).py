import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="ONLINE FOOD ORDER",
    page_icon="🍱"
)

#กำหนดราคาอาหาร
prices = {
    "อาหารจานเดียว":40,
    "อาหารตามสั่ง":50,
    "ของหวาน":20
}

#แสดงหัวข้อเว็บไซต์
st.title("🍱ONLINE FOOD ORDER")
st.write("โปรแกรมสั่งอาหารออนไลน์")

st.divider()

#แสดงประเภทอาหาร
st.subheader("ประเภทอาหาร")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("อาหารจานเดียว")
  st.write("60 บาท")

with col2:
  st.info("อาหารตามสั่ง")
  st.write("70 บาท")

with col3:
  st.info("ของหวาน")
  st.write("40 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทอาหาร",
    ["อาหารจานเดียว","อาหารตามสั่ง","ของหวาน"]
)
quantity = st.number_input(
    "จำนวนอาหาร",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาอาหาร
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อจาน: ",price,"บาท")
st.write("จำนวน: ",quantity,"ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้ออาหารเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทอาหาร:",ticket)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อจาน:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("ONLINE FOOD ORDER")
