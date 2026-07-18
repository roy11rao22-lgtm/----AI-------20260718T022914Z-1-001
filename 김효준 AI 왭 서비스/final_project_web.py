import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI 진로 상담소", page_icon="🎓")

# 2. 사이드바(왼쪽 서랍 메뉴) 꾸미기
with st.sidebar:
    st.title("환영합니다!")
    st.success("당신의 진로 고민을 무엇이든 예기헤주세요")
    st.info("이 챗봇은 Google Gemini AI 모델로 작동됩니다.")
    st.divider() #가로줄
    st.write("만든이: 창신중학교 김효준")
    st.write("개발 기간:2026")

st.title("🎓 나만의 AI 진로 상담 챗봇")
st.subheader("무엇이든 물어보세요! 친절하게 답해드립니다.")
st.divider() # 가로줄

MY_API_KEY="AIzaSyASEIaGQAR3YhZm3pDxxUTj28TQ5kzlrhk"
genai.configure(api_key=MY_API_KEY)

models=genai.list_models()
for model in models:
    print(model.name)

my_rule="너는 고등학생의 진로롸 학업 고민을 상담해주는 친절하고 전문적인 멘토야. 무조건 존댓말을 쓰고, 따뜻하게 위로해줘."
model = genai.GenerativeModel(model_name='gemini-2.5-flash', system_instruction=my_rule)

if "chat_session" not in st.session_state:
    st.session_state["chat_session"] = model.start_chat(history=[])
    
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "ai", "content": "안녕하세요! 어떤 고민이 있으신가요?"}]

for msg in st.session_state["messages"]:
    # 역할이 user면 사람 이모티콘, ai면 로봇 이모티콘을 말풍선 옆에 붙입니다.
    icon = "🧑‍🎓" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=icon):
        st.markdown(msg["content"])

# 7. 사용자 채팅 입력 창
user_text = st.chat_input("여기에 질문을 입력하고 엔터를 누르세요.")

if user_text:
    
    # 내 질문을 화면에 그리고 메모리에 저장
    with st.chat_message("user", avatar="🧑‍🎓"):
        st.markdown(user_text)
    st.session_state["messages"].append({"role": "user", "content": user_text})
    
    # 구글 AI에게 질문을 보내고 답변을 받아옴
    with st.spinner("AI 멘토가 열심히 고민하며 답변을 작성 중입니다..."):
        response = st.session_state["chat_session"].send_message(user_text)
    
    # AI의 답변을 화면에 그리고 메모리에 저장
    with st.chat_message("ai", avatar="🤖"):
        st.markdown(response.text)
    st.session_state["messages"].append({"role": "ai", "content": response.text})




