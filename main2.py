
import streamlit as st
from datetime import datetime

# 데이터 정의 (MBTI별 직업 추천 및 특징)
mbti_careers = {
    'ISTJ': {
        'title': '💼 세상의 소금형 (ISTJ) 💼',
        'desc': '신중하고 철저하며 정확합니다. 규칙을 준수하고 체계적인 환경에서 빛을 발합니다. 🧱🧱',
        'jobs': ['🏢 공무원', '⚖️ 법률가', '📊 회계사', '👮 경찰관/군인', '👨‍🏫 정보보안 전문가', '🔬 임상 병리사']
    },
    'ISFJ': {
        'title': '💖 임금님 뒤의 권력형 (ISFJ) 💖',
        'desc': '성실하고 온화하며 협조적입니다. 타인의 필요에 민감하고 책임감이 강합니다. 🥰🌿',
        'jobs': ['👩‍⚕️ 간호사', '👨‍🏫 초등학교 교사', '📚 사서', '👩‍🍳 요리사', '🐶 수의 테크니션', '🏦 은행원']
    },
    'INFJ': {
        'title': '🕊️ 예언자형 (INFJ) 🕊️',
        'desc': '인내심이 강하고 독창적입니다. 타인을 돕는 것에 헌신하며 삶의 의미를 추구합니다. ✨🔮',
        'jobs': ['🧠 심리학자/상담가', '👩‍🏫 대학 교수', '📖 작가', '🎨 디자이너', '👩‍⚕️ 물리 치료사', '🌍 NGO 활동가']
    },
    'INTJ': {
        'title': '💡 과학자형 (INTJ) 💡',
        'desc': '전략적이고 분석적이며 지적 호기심이 많습니다. 복잡한 문제를 해결하는 것을 즐깁니다. 🧠🔭',
        'jobs': ['👨‍💻 소프트웨어 개발자', '📈 재무 분석가', '⚖️ 변호사', '🔬 물리학자', '🖥️ 시스템 분석가', '🏢 경영 컨설턴트']
    },
    'ISTP': {
        'title': '🔧 백과사전형 (ISTP) 🔧',
        'desc': '조용하고 관찰력이 뛰어나며 현실적입니다. 도구 사용에 능하고 문제 해결에 빠릅니다. 🛠️🚗',
        'jobs': ['👨‍🔧 엔지니어', '🚓 경찰관', '👨‍🍳 전문 요리사', '✈️ 항공기 조종사', '👩‍💻 컴퓨터 프로그래머', '🏀 운동선수']
    },
    'ISFP': {
        'title': '🎨 성인군자형 (ISFP) 🎨',
        'desc': '온화하고 조화롭고 겸손합니다. 현재 순간을 즐기며 예술적 감각이 뛰어납니다. ✨🦋',
        'jobs': ['👩‍🎨 화가/일러스트레이터', '📸 사진작가', '🎼 음악가', '💇‍♂️ 헤어 디자이너', '🌿 정원사', '👩‍⚕️ 조무사']
    },
    'INFP': {
        'title': '🌸 잔다르크형 (INFP) 🌸',
        'desc': '이상주의적이고 창의적이며 호기심이 많습니다. 개인적인 가치를 중요시합니다. 💫📖',
        'jobs': ['👩‍🏫 작가', '🎨 시각 예술가', '🧠 심리 상담가', '🎬 영화 제작자', '🌎 사회 활동가', '📚 번역가']
    },
    'INTP': {
        'title': '🤔 아이디어형 (INTP) 🤔',
        'desc': '비판적이고 창의적이며 분석적입니다. 복잡한 이론과 논리를 탐구하는 것을 좋아합니다. 🔬💻',
        'jobs': ['👨‍💻 소프트웨어 엔지니어', '💻 컴퓨터 프로그래머', '🔬 과학자', '📊 통계학자', '🏢 경영 전략가', '👨‍🏫 대학 강사']
    },
    'ESTP': {
        'title': '🏃‍♂️ 수완좋은 활동가형 (ESTP) 🏃‍♂️',
        'desc': '활동적이고 현실적이며 도전을 즐깁니다. 즉각적인 문제 해결에 능하고 사교적입니다. 📢🔥',
        'jobs': ['👨‍💼 영업 마케터', '💼 기업가', '👮 경찰관', '🚗 자동차 딜러', '👨‍🍳 요리사', '🚒 소방관']
    },
    'ESFP': {
        'title': '🎉 사교적인 연예인형 (ESFP) 🎉',
        'desc': '열정적이고 친절하며 낙천적입니다. 현재 순간을 즐기고 타인을 즐겁게 합니다. 🥳🎤',
        'jobs': ['🎤 연예인/배우', '🎉 이벤트 기획자', '👨‍🏫 초등학교 교사', '🛫 승무원', '🏨 호텔리어', '🏀 전문 코치']
    },
    'ENFP': {
        'title': '✨ 스파크형 (ENFP) ✨',
        'desc': '창의적이고 열정적이며 활기 넘칩니다. 새로운 아이디어에 흥분하고 타인을 영감합니다. 🌈🌟',
        'jobs': ['📚 작가/저널리스트', '💻 PR 전문가', '👩‍🏫 예술 강사', '🌈 커뮤니티 개발자', '👨‍🍳 레스토랑 경영자', '📈 스타트업 창업가']
    },
    'ENTP': {
        'title': '⚖️ 발명가형 (ENTP) ⚖️',
        'desc': '지적 호기심이 많고 논쟁을 즐깁니다. 새로운 아이디어를 제안하고 비전을 제시합니다. 💡🗣️',
        'jobs': ['👨‍💼 변호사', '💼 기업가', '👩‍💻 소프트웨어 개발자', '📢 마케팅 전문가', '📰 언론인', '👨‍🏫 대학 교수']
    },
    'ESTJ': {
        'title': '⚖️ 사업가형 (ESTJ) ⚖️',
        'desc': '현실적이고 논리적이며 조직적입니다. 명확한 규칙을 준수하고 리더십을 발휘합니다. 🏢👔',
        'jobs': ['🏢 경영 관리자', '💼 기업 임원', '👮 경찰관/군 장교', '👨‍🏫 교장 선생님', '🚗 자동차 딜러', '👮 변호사']
    },
    'ESFJ': {
        'title': '💖 친선도모형 (ESFJ) 💖',
        'desc': '협조적이고 동정심이 많고 따뜻합니다. 타인을 돕고 조화로운 환경을 만듭니다. 🥰🤝',
        'jobs': ['👩‍⚕️ 간호사', '👨‍🏫 초등학교 교사', '📚 사서', '👩‍🍳 요리사', '🐶 수의 테크니션', '🏦 은행원']
    },
    'ENFJ': {
        'title': '🕊️ 언변능숙형 (ENFJ) 🕊️',
        'desc': '사교적이고 열정적이며 책임감이 강합니다. 타인의 성장을 돕고 조화로운 관계를 중요시합니다. 📢💓',
        'jobs': ['👨‍🏫 대학 교수/교사', '🧠 심리학자/상담가', '🌍 NGO 활동가', '💻 PR 전문가', '🏨 호텔 지배인', '🏥 병원 행정가']
    },
    'ENTJ': {
        'title': '💡 지도자형 (ENTJ) 💡',
        'desc': '단호하고 분석적이며 목표 지향적입니다. 비전을 제시하고 조직을 이끄는 것을 즐깁니다. 🏢🚀',
        'jobs': ['🏢 기업 임원', '💼 기업가', '📈 재무 관리자', '👩‍💻 소프트웨어 개발자', '⚖️ 변호사', '👨‍🏫 대학 강사']
    },
}

# 앱 설정
st.set_page_config(
    page_title="🌈✨🌟 나만의 MBTI 맞춤 진로 탐험 🔍🚀📚",
    page_icon="🌈",
    layout="wide",
)

# 메인 헤더 및 소개
st.markdown("<h1 style='text-align: center; color: #6a1b9a;'>🌈✨🌟 나만의 MBTI 맞춤 진로 탐험 🔍🚀📚</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: #ff6f61;'>초대한 화려하고 멋지고 예쁜 진로 교육 사이트야! 😍💖</h3>", unsafe_allow_html=True)
st.write("---")

# MBTI 선택
st.markdown("## ✨ 당신의 MBTI를 선택해 주세요! ✨")
selected_mbti = st.selectbox("", list(mbti_careers.keys()), key="mbti_select", label_visibility="collapsed")

# 결과 표시
if selected_mbti:
    mbti_info = mbti_careers[selected_mbti]
    st.write("---")
    
    # MBTI 특징 표시
    st.markdown(f"### ✨ {mbti_info['title']} ✨")
    st.write(mbti_info['desc'])
    
    # 추천 직업 표시 (이모지와 함께 화려하게)
    st.markdown("---")
    st.balloons()
    
    with st.container():
        left_col, center_col, right_col = st.columns([1, 4, 1])
        with center_col:
            st.info(f"### 💖 {selected_mbti}에게 추천하는 직업 목록! 💖")
            
            for job in mbti_info['jobs']:
                st.write(f"- {job}")
            
            st.success(f"💖 {selected_mbti}의 특징을 살려, 멋진 미래를 펼쳐봐! 💖")

# 화려함 추가를 위한 이모지 및 장식
st.write("---")
st.markdown("<h3 style='text-align: center; color: #ff6f61;'>💖 멋진 진로를 찾길 바라! 💖</h3>", unsafe_allow_html=True)
st.write("---")

# 푸터
footer = f"""
    <style>
    .footer {{
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: transparent;
        color: lightgrey;
        text-align: center;
        padding: 10px;
    }}
    </style>
    <div class="footer">
        <p>🌟 ✨ {datetime.now().year} - 나만의 MBTI 진로 탐험 ✨ 🌟</p>
    </div>
"""
st.markdown(footer, unsafe_allow_html=True)
