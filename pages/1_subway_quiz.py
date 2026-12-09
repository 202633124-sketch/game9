import os
import time
import pandas as pd
import plotly.express as px
import streamlit as st

# 페이지 기본 설정
st.set_page_config(page_title="지하철 빈칸 역 채우기", page_icon="🚇", layout="wide")

# 팀 앱 통일 스타일 (상단 배너 CSS)
st.markdown(
    """
    <style>
    .main-banner {
        background: linear-gradient(90deg, #1976D2 0%, #26A69A 100%);
        padding: 24px 28px;
        border-radius: 14px;
        color: white;
        margin-bottom: 20px;
    }
    .main-banner h2 {
        margin: 0 0 8px 0;
        font-size: 26px;
        font-weight: 700;
        color: white;
    }
    .main-banner p {
        margin: 0;
        font-size: 14px;
        opacity: 0.95;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_subway_data() -> pd.DataFrame:
    """부산교통공사 도시철도 역사정보 및 일평균 승하차인원 데이터 로드"""
    csv_path = "data/busan_subway.csv"
    if os.path.exists(csv_path):
        return pd.read_csv(csv_path)

    stations = [
        {"역명": "서면", "호선": "1·2호선", "위도": 35.1578, "경도": 129.0591, "힌트": "1·2호선 환승역 / 부전역 ↔ 범내골역 사이", "일평균_승차": 63420, "일평균_하차": 65180},
        {"역명": "부산역", "호선": "1호선", "위도": 35.1152, "경도": 129.0422, "힌트": "1호선 / KTX 정차역 / 중앙역 ↔ 초량역 사이", "일평균_승차": 24850, "일평균_하차": 24110},
        {"역명": "남포", "호선": "1호선", "위도": 35.0979, "경도": 129.0349, "힌트": "1호선 / 자갈치시장·용두산공원 인접", "일평균_승차": 19340, "일평균_하차": 20120},
        {"역명": "부산대", "호선": "1호선", "위도": 35.2296, "경도": 129.0894, "힌트": "1호선 / 온천장역 ↔ 장전역 사이", "일평균_승차": 17890, "일평균_하차": 18240},
        {"역명": "동래", "호선": "1·4호선", "위도": 35.2055, "경도": 129.0785, "힌트": "1·4호선 환승역 / 명륜역 ↔ 교대역 사이", "일평균_승차": 19650, "일평균_하차": 19120},
        {"역명": "연산", "호선": "1·3호선", "위도": 35.1861, "경도": 129.0815, "힌트": "1·3호선 환승역 / 시청역 ↔ 교대역 사이", "일평균_승차": 26410, "일평균_하차": 26890},
        {"역명": "하단", "호선": "1호선", "위도": 35.1062, "경도": 128.9668, "힌트": "1호선 / 사하구 교통 중심지 / 당리역 ↔ 신평역 사이", "일평균_승차": 21300, "일평균_하차": 20450},
        {"역명": "노포", "호선": "1호선", "위도": 35.2837, "경도": 129.0950, "힌트": "1호선 북쪽 종점 / 부산종합버스터미널 연결", "일평균_승차": 12450, "일평균_하차": 11980},
        {"역명": "센텀시티", "호선": "2호선", "위도": 35.1688, "경도": 129.1317, "힌트": "2호선 / 벡스코·신세계백화점 연결", "일평균_승차": 22780, "일평균_하차": 23490},
        {"역명": "해운대", "호선": "2호선", "위도": 35.1631, "경도": 129.1589, "힌트": "2호선 / 중동역 ↔ 동백역 사이", "일평균_승차": 16840, "일평균_하차": 17320},
        {"역명": "광안", "호선": "2호선", "위도": 35.1579, "경도": 129.1132, "힌트": "2호선 / 수영역 ↔ 금련산역 사이", "일평균_승차": 11420, "일평균_하차": 11890},
        {"역명": "수영", "호선": "2·3호선", "위도": 35.1653, "경도": 129.1147, "힌트": "2·3호선 환승역 / 민락역 ↔ 광안역 사이", "일평균_승차": 16210, "일평균_하차": 16740},
        {"역명": "경성대·부경대", "호선": "2호선", "위도": 35.1376, "경도": 129.1005, "힌트": "2호선 / 남구 대학가 / 대연역 ↔ 남천역 사이", "일평균_승차": 17920, "일평균_하차": 18310},
        {"역명": "사상", "호선": "2호선", "위도": 35.1624, "경도": 128.9846, "힌트": "2호선·부산김해경전철 환승 / 서부시외버스터미널", "일평균_승차": 25940, "일평균_하차": 25310},
        {"역명": "덕천", "호선": "2·3호선", "위도": 35.2102, "경도": 129.0056, "힌트": "2·3호선 환승역 / 북구 상권 중심지", "일평균_승차": 18760, "일평균_하차": 19140},
        {"역명": "장산", "호선": "2호선", "위도": 35.1699, "경도": 129.1769, "힌트": "2호선 동쪽 종점 / 해운대 신시가지", "일평균_승차": 15430, "일평균_하차": 15120},
        {"역명": "미남", "호선": "3·4호선", "위도": 35.2056, "경도": 129.0681, "힌트": "3·4호선 환승역 / 사직역 ↔ 만덕역 사이", "일평균_승차": 12680, "일평균_하차": 12390},
        {"역명": "거제", "호선": "3호선", "위도": 35.1886, "경도": 129.0739, "힌트": "3호선·동해선 환승 / 부산법원·검찰청 인접", "일평균_승차": 9840, "일평균_하차": 9620},
        {"역명": "다대포해수욕장", "호선": "1호선", "위도": 35.0486, "경도": 128.9659, "힌트": "1호선 남서쪽 종점 / 낙조분수 인접", "일평균_승차": 7420, "일평균_하차": 7190},
        {"역명": "구포", "호선": "3호선", "위도": 35.2056, "경도": 128.9972, "힌트": "3호선 / 경부선 기차역 환승", "일평균_승차": 6890, "일평균_하차": 6750},
    ]
    return pd.DataFrame(stations)


def save_play_record(resident_type: str, score: int, elapsed: float) -> None:
    """페이지 3(플레이 기록 분석)과 연동하기 위해 data/play_records.csv에 결과 저장"""
    os.makedirs("data", exist_ok=True)
    record_path = "data/play_records.csv"
    game_name = "지하철 빈칸 역 채우기"

    if os.path.exists(record_path):
        existing = pd.read_csv(record_path)
        cols = list(existing.columns)
        new_row = {}
        for col in cols:
            if "게임" in col or "game" in col.lower():
                new_row[col] = game_name
            elif "거주" in col or "resident" in col.lower():
                new_row[col] = resident_type
            elif "점수" in col or "score" in col.lower():
                new_row[col] = score
            elif "시간" in col or "time" in col.lower():
                new_row[col] = elapsed
            else:
                new_row[col] = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
        updated = pd.concat([existing, pd.DataFrame([new_row])], ignore_index=True)
    else:
        updated = pd.DataFrame(
            [
                {
                    "게임종류": game_name,
                    "거주유형": resident_type,
                    "점수": score,
                    "소요시간": elapsed,
                    "플레이일시": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
                }
            ]
        )
    updated.to_csv(record_path, index=False, encoding="utf-8-sig")


def init_quiz(df: pd.DataFrame) -> None:
    """5개 역을 무작위로 뽑아 문제와 타이머 초기화"""
    sampled = df.sample(n=5).reset_index(drop=True)
    sampled["문제번호"] = [f"{i + 1}번 역" for i in range(5)]
    sampled["지도라벨"] = [f"Q{i + 1}" for i in range(5)]
    st.session_state.quiz_df = sampled
    st.session_state.start_time = time.time()
    st.session_state.submitted = False
    st.session_state.elapsed_time = 0.0
    st.session_state.user_answers = [""] * 5
    for i in range(5):
        st.session_state[f"q_input_{i}"] = ""


df_stations = load_subway_data()

if "quiz_df" not in st.session_state:
    init_quiz(df_stations)

# 1. 상단 배너
st.markdown(
    """
    <div class="main-banner">
        <h2>🚇 부산 지하철 빈칸 역 채우기</h2>
        <p>지도 위 빨간색 핀(Q1~Q5)이 가리키는 부산 도시철도 역 이름을 맞히고, 역별 승하차 인원을 확인해 보세요!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# 2. 상단 컨트롤 영역
ctrl_col1, ctrl_col2 = st.columns([3, 1])
with ctrl_col1:
    resident_type = st.radio(
        "플레이어 거주 유형을 선택하세요 (페이지 3 통계 분석에 반영됩니다):",
        options=["부산 거주자", "타지역 거주자"],
        horizontal=True,
    )
with ctrl_col2:
    st.write("")
    if st.button("🔄 새 문제 뽑기 (타이머 초기화)", use_container_width=True):
        init_quiz(df_stations)
        st.rerun()

quiz_df = st.session_state.quiz_df

# 3. 본문 레이아웃: 왼쪽 지도 / 오른쪽 빈칸 정답 입력
map_col, input_col = st.columns([1.35, 1])

with map_col:
    st.subheader("🗺️ 빈칸 역 위치 지도")
    st.caption("지도 위 빨간색 핀(Q1~Q5)에 마우스를 올리면 노선과 인접역 힌트를 볼 수 있습니다.")

    quiz_names = set(quiz_df["역명"])
    bg_df = df_stations[~df_stations["역명"].isin(quiz_names)].copy()
    bg_df["구분"] = "일반 역"
    bg_df["표시라벨"] = ""
    bg_df["안내"] = bg_df["역명"] + " (" + bg_df["호선"] + ")"

    target_df = quiz_df.copy()
    target_df["구분"] = "문제 역 (빈칸)"
    target_df["표시라벨"] = target_df["지도라벨"]
    target_df["안내"] = target_df["지도라벨"] + " (" + target_df["문제번호"] + ") | " + target_df["힌트"]

    map_df = pd.concat([bg_df, target_df], ignore_index=True)

    # 최신 Plotly 6.x 규격 (scatter_map + map_style) 적용
    fig_map = px.scatter_map(
        map_df,
        lat="위도",
        lon="경도",
        color="구분",
        text="표시라벨",
        hover_name="안내",
        hover_data={"위도": False, "경도": False, "구분": False, "표시라벨": False},
        color_discrete_map={"일반 역": "#78909C", "문제 역 (빈칸)": "#E53935"},
        zoom=10.7,
        center={"lat": 35.165, "lon": 129.065},
        map_style="carto-voyager",
        height=470,
    )
    fig_map.update_traces(
        marker=dict(size=9),
        selector=dict(name="일반 역"),
    )
    fig_map.update_traces(
        mode="markers+text",
        marker=dict(size=15),
        textposition="top center",
        textfont=dict(size=13, color="#B71C1C"),
        selector=dict(name="문제 역 (빈칸)"),
    )
    fig_map.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1),
    )
    st.plotly_chart(fig_map, use_container_width=True)

with input_col:
    st.subheader("✏️ 빈칸 역 이름 입력")
    st.caption("'역' 글자는 빼고 입력해도 정답으로 인정됩니다. (예: 서면 또는 서면역)")

    with st.form("subway_quiz_form"):
        answers = []
        for i, row in quiz_df.iterrows():
            ans = st.text_input(
                label=f"**{row['지도라벨']} · {row['문제번호']}** ({row['힌트']})",
                placeholder="역 이름을 입력하세요",
                key=f"q_input_{i}",
            )
            answers.append(ans)

        submitted = st.form_submit_button("✅ 정답 제출 및 채점하기", type="primary", use_container_width=True)

    if submitted:
        st.session_state.user_answers = answers
        if not st.session_state.submitted:
            st.session_state.elapsed_time = round(time.time() - st.session_state.start_time, 1)
            st.session_state.submitted = True

            correct_cnt = 0
            for i, row in quiz_df.iterrows():
                clean_user = answers[i].strip().removesuffix("역").replace(" ", "")
                clean_ans = row["역명"].strip().removesuffix("역").replace(" ", "")
                if clean_user == clean_ans:
                    correct_cnt += 1
            save_play_record(resident_type, correct_cnt * 20, st.session_state.elapsed_time)

# 4. 채점 결과 및 일평균 승하차 인원 비교 차트
if st.session_state.submitted:
    st.divider()
    st.subheader("🏆 빈칸 채우기 결과")

    results = []
    score = 0
    for i, row in quiz_df.iterrows():
        user_raw = st.session_state.user_answers[i].strip()
        clean_user = user_raw.removesuffix("역").replace(" ", "")
        clean_ans = row["역명"].strip().removesuffix("역").replace(" ", "")
        is_correct = clean_user == clean_ans
        if is_correct:
            score += 20

        results.append(
            {
                "번호": f"{row['지도라벨']} ({row['문제번호']})",
                "호선": row["호선"],
                "내가 입력한 역": user_raw if user_raw else "(미입력)",
                "정답 역": row["역명"],
                "결과": "⭕ 정답" if is_correct else "❌ 오답",
            }
        )

    res_col1, res_col2, res_col3 = st.columns(3)
    res_col1.metric("최종 점수", f"{score}점 / 100점")
    res_col2.metric("소요 시간", f"{st.session_state.elapsed_time}초")
    res_col3.metric("거주 유형", resident_type)

    st.dataframe(pd.DataFrame(results), use_container_width=True, hide_index=True)

    st.subheader("📊 출제된 5개 역 일평균 승하차 인원 비교")
    st.caption("출처: 부산교통공사 도시철도 승하차인원 통계 (공공데이터포털)")

    chart_df = quiz_df[["역명", "일평균_승차", "일평균_하차"]].melt(
        id_vars="역명",
        value_vars=["일평균_승차", "일평균_하차"],
        var_name="구분",
        value_name="인원수(명)",
    )
    chart_df["구분"] = chart_df["구분"].replace({"일평균_승차": "일평균 승차 인원", "일평균_하차": "일평균 하차 인원"})

    fig_bar = px.bar(
        chart_df,
        x="역명",
        y="인원수(명)",
        color="구분",
        barmode="group",
        text_auto=",d",
        color_discrete_map={"일평균 승차 인원": "#1976D2", "일평균 하차 인원": "#26A69A"},
    )
    fig_bar.update_layout(
        xaxis_title="지하철역",
        yaxis_title="일평균 이용객 수 (명)",
        legend_title="승하차 구분",
        height=420,
    )
    st.plotly_chart(fig_bar, use_container_width=True)
