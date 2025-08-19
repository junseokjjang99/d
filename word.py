import streamlit as st
import random

st.set_page_config(page_title="영단어 암기 퀴즈", page_icon="✏️", layout="centered")

st.title("✏️ 영단어 암기 퀴즈 앱 (주관식)")

# 입력창에서 단어 리스트 받기 (형식: 영어=뜻, 줄바꿈으로 구분)
st.subheader("단어 리스트 입력")
word_input = st.text_area(
    "단어를 '영어=뜻' 형식으로 줄바꿈해서 입력하세요.",
    height=200,
    placeholder="예)\napple=사과\nbanana=바나나\ncomputer=컴퓨터"
)

# 단어 파싱
words = {}
if word_input.strip():
    for line in word_input.strip().split("\n"):
        if "=" in line:
            eng, kor = line.split("=", 1)
            words[eng.strip()] = kor.strip()

if words:
    st.success(f"총 {len(words)}개의 단어가 등록되었습니다.")

    # 세션 초기화
    if "quiz_list" not in st.session_state:
        st.session_state.quiz_list = list(words.items())
        random.shuffle(st.session_state.quiz_list)
        st.session_state.current = 0
        st.session_state.score = 0

    # 현재 문제
    if st.session_state.current < len(st.session_state.quiz_list):
        eng, kor = st.session_state.quiz_list[st.session_state.current]
        st.subheader(f"Q{st.session_state.current+1}. '{eng}' 의 뜻은 무엇일까요?")

        answer = st.text_input("정답을 입력하세요:")

        if st.button("정답 확인"):
            if answer.strip() == kor:
                st.success("✅ 정답입니다!")
                st.session_state.score += 1
            else:
                st.error(f"❌ 오답! 정답은 '{kor}' 입니다.")

            st.session_state.current += 1
            st.experimental_rerun()

    else:
        st.subheader("🎉 퀴즈 완료!")
        st.write(f"총 {len(st.session_state.quiz_list)} 문제 중 {st.session_state.score}개 맞췄습니다.")
        if st.button("다시 시작"):
            del st.session_state.quiz_list
            del st.session_state.current
            del st.session_state.score
