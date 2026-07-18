import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. 웹사이트 기본 디자인 설정 (layout="wide"는 화면을 넓게 쓰겠다는 뜻입니다)
st.set_page_config(page_title="AI 스토리텔러", page_icon="🖼️", layout="wide")

st.title("🖼️ 김효준 AI 이미지 스토리텔러")
st.subheader("사진을 올리면 인공지능이 멋진 이야기를 만들어 드립니다.")
st.subheader("창신중학교 3학년")
st.divider()

# 2. 구글 AI 연결 준비
# 선생님이 칠판에 적어주신 API Key를 따옴표 안에 넣으세요.
MY_API_KEY = "AIzaSyB2qMk4WCvTguFVtOnjz0p75EhBvmBJJ84"
genai.configure(api_key=MY_API_KEY)

models = genai.list_models()
for model in models:
    print(model.name)


# 텍스트(글)와 이미지(사진)를 모두 볼 수 있는 최신 멀티모달 AI를 선택합니다.
model = genai.GenerativeModel('gemini-3-flash-preview')
# 3. 화면을 두 칸으로 나누기 (col1: 왼쪽, col2: 오른쪽)
col1, col2 = st.columns(2)

# 왼쪽 화면(col1) 영역 꾸미기
with col1:
    st.info("여기에 사진을 업로드해 주세요.")
    
    # 파일 업로드 버튼 생성 (jpg, png 파일만 허용)
    uploaded_file = st.file_uploader("이미지 선택", type=["jpg", "png", "jpeg"])
    
    # 만약 사용자가 사진을 정상적으로 올렸다면? 화면에 사진을 보여줍니다.
    if uploaded_file is not None:
        # 사진 파일을 파이썬이 읽을 수 있게 변환
        image = Image.open(uploaded_file)
        # 화면 폭에 맞춰서 예쁘게 사진 띄우기
        st.image(image, use_container_width=True)

# 오른쪽 화면(col2) 영역 꾸미기
with col2:
    st.success("AI의 분석 및 스토리텔링 결과")
    
    # 4. 분석 시작 버튼 만들기
    # 사진이 올라와 있을 때만 버튼이 작동하도록 if문을 씁니다.
    if uploaded_file is not None:
#버튼을 클릭했다면 아래 로직을 실행합니다.
        if st.button("✨ 이 사진으로 이야기 만들기"):
# AI가 글을 쓰는 동안 화면에 빙글빙글 로딩 표시를 띄워줍니다.
            with st.spinner("AI가 사진을 뚫어지게 관찰하며 글을 쓰는 중입니다..."):
                
                # AI에게 내릴 명령(프롬프트) 작성
                prompt = "이 사진을 보고 느껴지는 분위기를 묘사하고, 이 사진 속에 숨겨진 창의적이고 감동적인 짧은 소설을 하나 지어주세요."
                
                # AI에게 명령어(prompt)와 사진(image)을 동시에 전달하고 답변을 받아옵니다.
                response = model.generate_content([prompt, image])
                
                # AI가 써준 소설을 웹사이트에 출력합니다.
                st.write(response.text)
                
                # 축하의 의미로 화면에 풍선이 날아가는 특수효과를 줍니다.
                st.balloons()
                
    else:
        # 아직 사진을 안 올렸을 때 보여주는 안내 문구
        st.write("👈 먼저 왼쪽에서 사진을 업로드해 주세요.")

