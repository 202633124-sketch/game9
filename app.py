# =============================================================
#  [메인 페이지]  담당: 팀장
#  실행 방법:  streamlit run app.py
#
#  팀장은 아래 "✏️ 여기만 바꾸세요" 부분의 글자만 바꾸면 됩니다.
#  팀원 페이지를 합칠 때는 4) 페이지 목록에 한 줄씩 추가하세요.
#  코드는 고치지 않아도 됩니다.
# =============================================================
from pathlib import Path

import streamlit as st

# ✏️ 여기만 바꾸세요 ------------------------------------------

# 1) 앱 이름과 한 줄 소개
PROJECT_TITLE = "부산 지명 맞히기"
ONE_LINE = "부산 지명과 위치에 대해 알아가고, 구별 현황을 비교해 보는 게임입니다."

# 2) 목표 한 문장 (누가 / 무엇을 하려고 / 이 앱을 쓰나요?)
GOAL = "부산대학교 학생이 / 부산의 지하철 노선과 주요 명소의 위치 및 특징을 재밌게 학습하기 위해 / 이 앱을 씁니다."

# 3) 팀원 소개: (역할, 이름, 학과, 담당 페이지)
TEAM = [
    ("팀장", "이현정", "국어교육과", "메인 페이지"),
    ("팀원", "김성범", "노어노문학과", "지도 위 지하철 빈칸 역 채우기 게임 + 일평균 승하차 인원 비교 차트 "),
    ("팀원", "권세인", "윤리교육과", "대표명소와 해당 지명 스피드 매칭 + 해당 구 위치 및 한줄소개 차트"),
    ("팀원", "최승원", "고고학과", "플레이어의 거주 유형별(부산/타지역) 평균 점수 및 소요시간 비교 차트"),
]

# 4) 페이지 목록: (파일 경로, 아이콘, 메뉴에 보일 이름, 이 페이지에서 할 수 있는 것)
#    팀원 페이지를 pages 폴더에 넣고 여기에 한 줄씩 추가하세요.
#    여기 적은 순서대로 왼쪽 메뉴에 나옵니다.


PAGES = [
    ("pages/1_subway_quiz.py", "🚇", "부산 지하철 빈칸 역 채우기", "승하차 인원 비교 그래프"),
    ("pages/2_speed_matching.py", "🧩", "부산 대표명소 및 지명 스피드 매칭", "해당 구 위치 및 한줄소개 차트"),
    # ("pages/3_play_analysis.py", "📈", "분석 그래프", "거주 유형별 게임기록 분석"),
]
# 5) 데이터 출처 (데이터 이름과 어디서 받았는지)
DATA_SOURCES = [
    "예: 부산관광공사 비짓부산패스 관광지 여행일정 · 공공데이터포털 (2026년 11월 내려받음)",
    "부산 지하철 탑승객수 공공데이터포털 (2026년 11월 내려받음)"
]

# ------------------------------------------------------------


def show_header():
    st.title(PROJECT_TITLE)
    st.write(ONE_LINE)
    st.info(f"🎯 **목표**  \n{GOAL}")


def show_team():
    st.subheader("👥 팀원 소개")
    rows = [
        {"역할": role, "이름": name, "학과": major, "담당": page}
        for role, name, major, page in TEAM
    ]
    st.dataframe(rows, hide_index=True)


def show_pages():
    st.subheader("🗂️ 페이지 안내")
    st.caption("왼쪽 메뉴에서 페이지를 고르세요.")
    for _, icon, name, desc in PAGES:
        st.markdown(f"- {icon} **{name}**: {desc}")


def show_sources():
    st.subheader("📚 데이터 출처")
    for src in DATA_SOURCES:
        st.markdown(f"- {src}")


def home():
    show_header()
    show_team()
    show_pages()
    show_sources()


# ---------------- 여기부터는 바꾸지 마세요 ----------------
# 왼쪽 메뉴를 만들고, 고른 페이지를 보여 줍니다.
def main():
    st.set_page_config(page_title=PROJECT_TITLE, page_icon="🏠", layout="wide")
    here = Path(__file__).resolve().parent
    menu = [st.Page(home, title="메인", icon="🏠", default=True)]
    for path, icon, name, _ in PAGES:
        if (here / path).exists():
            menu.append(st.Page(path, title=name, icon=icon))
        else:
            st.sidebar.warning(f"파일이 없어요: {path}")
    st.navigation(menu).run()


main()
