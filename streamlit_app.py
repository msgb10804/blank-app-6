import streamlit as st

# 스트림릿 앱 제목
st.title("시험 일정 및 공부 계획 관리 앱")

# --- 기존 코드 1. 초기화 (스트림릿 세션 상태로 유지) ---
# 스트림릿은 새로고침될 때마다 코드가 처음부터 다시 실행되므로, 
# 데이터를 유지하기 위해 st.session_state를 사용합니다.
if "계획_리스트" not in st.session_state:
    st.session_state.계획_리스트 = []

시험_이름_리스트 = ["국어", "수학", "영어"]
남은_날짜_디데이_리스트 = ["5", "3", "4"]


# --- 기존 코드 2. 시험 일정 및 디데이 확인 ---
st.header("🔍 시험 일정 및 디데이 확인")

# input() 대신 st.text_input() 사용
입력받은_과목 = st.text_input("시험 과목 이름:")
found = False

# 사용자가 과목을 입력했을 때만 실행되도록 조건 추가 (스트림릿 동작 방식 맞춤)
if 입력받은_과목:
    for i in range(len(시험_이름_리스트)):
        if 시험_이름_리스트[i] == 입력받은_과목:  # 조건 : 리스트에 있는가?
            # print() 대신 st.success() 또는 st.write() 사용
            st.success(f"📅 {시험_이름_리스트[i]}: D-{남은_날짜_디데이_리스트[i]}")  # Yes
            found = True
            break

    if not found:
        st.error("해당 과목이 등록되지 않았습니다.")  # No(거짓)


# --- 기존 코드 3. 오늘의 할 일 추가 ---
st.header("📝 오늘의 할 일 추가")

# 웹 환경에서는 while True를 쓰면 브라우저가 무한 루프에 빠져 멈추게 됩니다.
# 따라서 사용자가 입력하고 '추가' 버튼을 누를 때마다 리스트에 추가되는 방식으로 구현합니다.
입력값 = st.text_input("오늘 공부 계획 (입력 후 '추가' 버튼 클릭):", key="plan_input")

if st.button("계획 추가"):
    if 입력값 == "종료" or 입력값 == "":
        st.warning("종료 키워드이거나 빈 값은 추가할 수 없습니다.")
    else:
        # 기존 계획_리스트.append(입력값) 구조 유지
        st.session_state.계획_리스트.append(입력값)
        st.toast(f"'{입력값}' 계획이 추가되었습니다!")

# 저장된 계획 리스트를 화면에 표시
st.subheader("현재 저장된 공부 계획")
if st.session_state.계획_리스트:
    for 순번, 계획 in enumerate(st.session_state.계획_리스트, 1):
        st.write(f"{순번}. {계획}")
else:
    st.info("아직 추가된 계획이 없습니다.")

# 리스트 초기화 버튼 (테스트 편의용)
if st.button("계획 전체 삭제"):
    st.session_state.계획_리스트 = []
    st.rerun()