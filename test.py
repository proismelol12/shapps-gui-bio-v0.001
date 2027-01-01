import streamlit as st
st.title("shapps GUI")

name=st.text_input("جیگر اسم کسی که میخوای ببینی کی هستش رو وارد کن")
if st.button("بزن بریم"):
    if name == "artless":
     st.text("راستش این شخص یه مارمولک واقعیه،اما تو دوران نبود نت واقعا تنها کسی بود که" \
    "باعث خنده همه میشد بازم ولی خیلی مارمولکی همینطور بشدت نیگری خیلی زیاد خیلی خیلی")
elif name == "kia":
    st.text("well, he made the goon clan one of the best group chats i ever got into"
    "and also he is the real GOON GOD")
elif name == "pm91":
    st.text("error code 666")
elif name == "sus_kado":
   st.text("nigga")
else:
   st.text("اسم شما در دیکشنری یافت نشد")

