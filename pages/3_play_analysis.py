import csv
import os
import streamlit as st

# 1. 공통 규칙: 페이지 제목과 담당자
st.title("플레이 기록 분석")
st.caption("담당: 최승원(고고학과)")

# 2. 데이터 폴더 및 CSV 파일 경로 설정 (없으면 샘플 데이터 자동 생성)
DATA_DIR = "data"
CSV_PATH = os.path.join(DATA_DIR, "play_records.csv")
FIELDNAMES = ["게임종류", "거주유형", "점수", "소요시간"]

SAMPLE_ROWS = [
    {"게임종류": "지하철 빈칸 채우기", "거주유형": "부산 거주자", "점수": 95, "소요시간": 35.0},
    {"게임종류": "지하철 빈칸 채우기", "거주유형": "부산 거주자", "점수": 90, "소요시간": 42.0},
    {"게임종류": "대표명소 스피드 매칭", "거주유형": "부산 거주자", "점수": 98, "소요시간": 31.0},
    {"게임종류": "대표명소 스피드 매칭", "거주유형": "부산 거주자", "점수": 89, "소요시간": 45.0},
    {"게임종류": "지하철 빈칸 채우기", "거주유형": "부산 거주자", "점수": 90, "소요시간": 43.0},
    {"게임종류": "지하철 빈칸 채우기", "거주유형": "타지역 거주자", "점수": 70, "소요시간": 62.0},
    {"게임종류": "지하철 빈칸 채우기", "거주유형": "타지역 거주자", "점수": 65, "소요시간": 68.0},
    {"게임종류": "대표명소 스피드 매칭", "거주유형": "타지역 거주자", "점수": 75, "소요시간": 58.0},
    {"게임종류": "대표명소 스피드 매칭", "거주유형": "타지역 거주자", "점수": 68, "소요시간": 65.0},
    {"게임종류": "지하철 빈칸 채우기", "거주유형": "타지역 거주자", "점수": 70, "소요시간": 65.0},
]


def _normalize_game_name(raw_name):
    if not raw_name:
        return "기타 게임"
    s = str(raw_name).strip()
    if "지하철" in s or "1페이지" in s or "subway" in s.lower():
        return "지하철 빈칸 채우기"
    if "스피드" in s or "명소" in s or "2페이지" in s or "speed" in s.lower():
        return "대표명소 스피드 매칭"
    return s


def load_or_create_data():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(CSV_PATH):
        with open(CSV_PATH, mode="w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(SAMPLE_ROWS)

    rows = []
    try:
        with open(CSV_PATH, mode="r", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if not row:
                    continue
                game_val = row.get("게임종류") or row.get("페이지") or row.get("game") or "지하철 빈칸 채우기"
                region_val = row.get("거주유형") or row.get("region") or "부산 거주자"
                score_raw = row.get("점수") or row.get("score") or 0
                time_raw = row.get("소요시간") or row.get("소요시간(초)") or row.get("time") or 0
                try:
                    score_val = float(score_raw)
                    time_val = float(time_raw)
                except (ValueError, TypeError):
                    continue
                rows.append({
                    "게임종류": _normalize_game_name(game_val),
                    "거주유형": str(region_val).strip(),
                    "점수": score_val,
                    "소요시간": time_val,
                })
    except Exception:
        rows = []

    if not rows:
        return [dict(r) for r in SAMPLE_ROWS]
    return rows


records = load_or_create_data()

# 3. 분석 조건 선택 (필터 기능)
st.subheader("1. 분석 조건 선택")
game_types = []
for r in records:
    if r["게임종류"] not in game_types:
        game_types.append(r["게임종류"])
selected_game = st.selectbox("분석할 게임을 선택하세요:", ["전체 게임"] + game_types)

if selected_game == "전체 게임":
    filtered = records
else:
    filtered = [r for r in records if r["게임종류"] == selected_game]

# 4. 거주 유형별 핵심 요약
busan_rows = [r for r in filtered if r["거주유형"] == "부산 거주자"]
other_rows = [r for r in filtered if r["거주유형"] == "타지역 거주자"]

busan_score = sum(r["점수"] for r in busan_rows) / len(busan_rows) if busan_rows else 0.0
busan_time = sum(r["소요시간"] for r in busan_rows) / len(busan_rows) if busan_rows else 0.0
other_score = sum(r["점수"] for r in other_rows) / len(other_rows) if other_rows else 0.0
other_time = sum(r["소요시간"] for r in other_rows) / len(other_rows) if other_rows else 0.0

st.subheader("2. 거주 유형별 핵심 요약")
col1, col2, col3 = st.columns(3)
col1.metric("총 플레이 횟수", f"{len(filtered)}회")
col2.metric(
    "부산 거주자 평균 점수",
    f"{busan_score:.1f}점" if busan_rows else "기록 없음",
    f"평균 {busan_time:.1f}초" if busan_rows else None,
)
col3.metric(
    "타지역 거주자 평균 점수",
    f"{other_score:.1f}점" if other_rows else "기록 없음",
    f"평균 {other_time:.1f}초" if other_rows else None,
)

# 5. 거주 유형별 평균 점수 및 소요 시간 비교 (막대그래프)
st.subheader("3. 거주 유형별 평균 점수 및 소요 시간 비교")


def render_bar_chart(title, unit, val1, val2, max_val):
    h1 = int((val1 / max_val) * 180) if max_val > 0 else 0
    h2 = int((val2 / max_val) * 180) if max_val > 0 else 0
    html = f"""
    <div style="border:1px solid #e6e9ef; border-radius:10px; padding:16px; background:#ffffff;">
        <div style="font-weight:600; font-size:15px; margin-bottom:12px; color:#262730;">{title}</div>
        <div style="display:flex; justify-content:space-around; align-items:flex-end; height:220px; border-bottom:1px solid #d0d5dd; padding:0 20px;">
            <div style="display:flex; flex-direction:column; align-items:center; width:90px;">
                <span style="font-size:13px; font-weight:600; margin-bottom:6px; color:#0068C9;">{val1:.1f}{unit}</span>
                <div style="width:56px; height:{h1}px; background:#0068C9; border-radius:6px 6px 0 0;"></div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; width:90px;">
                <span style="font-size:13px; font-weight:600; margin-bottom:6px; color:#2980b9;">{val2:.1f}{unit}</span>
                <div style="width:56px; height:{h2}px; background:#83C9FF; border-radius:6px 6px 0 0;"></div>
            </div>
        </div>
        <div style="display:flex; justify-content:space-around; padding:8px 20px 0 20px; font-size:13px; color:#555;">
            <div style="width:90px; text-align:center;">부산 거주자</div>
            <div style="width:90px; text-align:center;">타지역 거주자</div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


max_t = max(busan_time, other_time, 80.0)
c_left, c_right = st.columns(2)
with c_left:
    render_bar_chart("평균 점수 비교 (점)", "점", busan_score, other_score, 100.0)
with c_right:
    render_bar_chart("평균 소요 시간 비교 (초)", "초", busan_time, other_time, max_t)

# 6. 새 플레이 기록 추가 기능
st.divider()
st.subheader("4. 새 플레이 기록 추가")
with st.form("add_record_form"):
    c1, c2, c3, c4 = st.columns(4)
    new_game = c1.selectbox("게임 종류", ["지하철 빈칸 채우기", "대표명소 스피드 매칭"])
    new_region = c2.selectbox("거주 유형", ["부산 거주자", "타지역 거주자"])
    new_score = c3.number_input("점수", min_value=0, max_value=100, value=85)
    new_time = c4.number_input("소요 시간(초)", min_value=1.0, max_value=300.0, value=45.0)
    submitted = st.form_submit_button("기록 저장하기")

    if submitted:
        with open(CSV_PATH, mode="a", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writerow({
                "게임종류": new_game,
                "거주유형": new_region,
                "점수": new_score,
                "소요시간": new_time,
            })
        st.success("새 플레이 기록이 저장되었습니다!")
        st.rerun()
