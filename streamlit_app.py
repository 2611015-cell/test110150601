import streamlit as st

# 1. 페이지 설정 (웹 브라우저 탭에 표시될 정보)
st.set_page_config(
    page_title="홍길동의 포트폴리오",
    page_icon="👋",
    layout="centered"
)

# 2. 사이드바 구성 (연락처 및 링크)
with st.sidebar:
    st.image("https://via.placeholder.com/150", caption="홍길동 (Gildong Hong)") # 본인 사진 링크나 파일 경로로 대체
    st.markdown("### 📬 Contact")
    st.write("📧 Email: gildong@example.com")
    st.write("📱 Phone: 010-1234-5678")
    
    st.markdown("---")
    st.markdown("### 🔗 Links")
    st.markdown("[GitHub](https://github.com)")
    st.markdown("[Blog](https://velog.io)")

# 3. 메인 화면 - 타이틀 및 소개
st.title("👋 안녕하세요, 홍길동입니다!")
st.subheader("성장을 추구하는 데이터 분석가 / 웹 개발자입니다.")

st.write(
    """
    안녕하세요! 데이터로 문제를 해결하고, 사용자에게 가치를 주는 서비스를 만드는 것에 관심이 많습니다. 
    새로운 기술을 배우는 것을 즐기며, 동료들과의 협업을 소중히 생각합니다.
    """
)

st.markdown("---")

# 4. 핵심 역량 (Layout 분할 사용)
st.header("🛠️ Tech Skills")
col1, col2 = st.columns(2)

with col1:
    st.markdown("### Development")
    st.caption("Python, Streamlit, FastAPI")
    
with col2:
    st.markdown("### Data & DevOps")
    st.caption("SQL, Tableau, Git, Docker")

st.markdown("---")

# 5. 프로젝트 경험 (Expandable Box 사용)
st.header("💻 Projects")

with st.expander("📍 프로젝트 1: 스트림릿을 활용한 자기소개 웹앱 개발"):
    st.write("**기간:** 2026.05 - 2026.06")
    st.write("**설명:** 파이썬 기반의 스트림릿 프레임워크를 사용하여 개인 포트폴리오 웹사이트를 구축했습니다.")
    st.caption("사용 기술: Python, Streamlit, CSS")

with st.expander("📍 프로젝트 2: 공공 데이터를 활용한 상권 분석"):
    st.write("**기간:** 2026.01 - 2026.03")
    st.write("**설명:** 서울시 상권 데이터를 분석하여 업종별 매출 예측 모델을 구현했습니다.")
    st.caption("사용 기술: Pandas, Scikit-learn, Tableau")

st.markdown("---")

# 6. 한마디 남기기 (인터랙티브 기능)
st.header("💌 방명록")
visitor_name = st.text_input("이름을 입력해주세요:")
message = st.text_area("응원의 한마디를 남겨주세요!")

if st.button("메시지 보내기"):
    if visitor_name and message:
        st.success(f"🎉 {visitor_name}님, 소중한 의견 감사합니다! ({message})")
    else:
        st.warning("이름과 메시지를 모두 입력해주세요.")