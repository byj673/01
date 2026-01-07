import streamlit as st
import random
import time

# 함수: 게임 시작 페이지
def home_page():
    st.title("기억력 훈련 게임")
    st.write("게임에 오신 것을 환영합니다. 이 게임은 당신의 기억력을 테스트합니다!")
    if st.button("게임 시작"):
        game_page()

# 함수: 게임 페이지
def game_page():
    st.title("기억력 훈련")
    
    # 난이도 선택
    difficulty = st.selectbox("난이도를 선택하세요:", ["쉬움", "보통", "어려움"])

    # 난이도 설정
    if difficulty == "쉬움":
        num_elements = 3
        time_to_display = 3
    elif difficulty == "보통":
        num_elements = 5
        time_to_display = 5
    else:
        num_elements = 7
        time_to_display = 7

    # 랜덤 숫자 생성
    numbers = random.sample(range(1, 100), num_elements)
    
    # 숫자 출력
    st.write("기억해야 할 숫자들이 곧 나타납니다. 집중하세요!")
    time.sleep(2)
    
    # 숫자 표시
    st.write(f"숫자들: {numbers}")
    time.sleep(time_to_display)

    # 숫자 사라짐
    st.empty()
    
    # 사용자 입력 받기
    user_input = st.text_input("기억한 숫자를 입력하세요 (띄어쓰기로 구분):")
    
    # 입력이 맞는지 체크
    if user_input:
        user_numbers = list(map(int, user_input.split()))
        if user_numbers == numbers:
            st.success("정답입니다! 잘했어요.")
        else:
            st.error("틀렸습니다. 다시 시도해 보세요.")
        
        # 결과 페이지로 이동
        result_page()

# 함수: 결과 페이지
def result_page():
    st.title("게임 결과")
    st.write(f"최종 점수: {random.randint(50, 100)}점")  # 임시 점수
    if st.button("다시 시작"):
        home_page()

# 페이지 라우팅
def main():
    home_page()

if __name__ == "__main__":
    main()
