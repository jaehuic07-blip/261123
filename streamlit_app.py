import streamlit as st

st.set_page_config(page_title="자기소개", page_icon="🎉", layout="centered")

st.title("안녕하세요! 👋")
st.subheader("저의 자기소개 페이지에 오신 것을 환영합니다.")

st.markdown("---")

st.header("📌 기본 정보")
st.write("**이름:** 최재희")
st.write("**직업 / 역할:** 대학생")
st.write("**관심 분야:** 교육")

st.markdown("---")

st.header("🧩 간단한 소개")
st.write(
    "안녕하세요! 저는 청주교육대학교 1학년 영어과 261123 최재희입니다. "
    "이 페이지는 저에 대한 기본 정보를 빠르게 확인할 수 있도록 구성되어 있습니다."
)

st.markdown("---")

st.header("✨ 주요 역량")
st.write("- 과제미루기")
st.write("- 강아지산책")
st.write("- 계획표짜기")

st.markdown("---")

st.header("📫 연락 및 더 알아보기")
st.write("- 이메일: jaehuic07@gmail.com")
st.write("- GitHub: jaehuic07-blip")

st.markdown("---")

st.info("이 내용을 원하는 대로 수정하고 본인의 정보로 바꿔 사용하세요.")
