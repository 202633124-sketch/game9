# 🏠 부산 지명 맞히기 (Busan Place Quiz)

부산 지명과 위치에 대해 알아가고, 구별 현황을 비교해 보는 Streamlit 기반 인터랙티브 학습·게임 웹 애플리케이션입니다.

## 🎯 프로젝트 목표
> 부산대학교 학생이 / 부산의 지하철 노선과 주요 명소의 위치 및 특징을 재밌게 학습하기 위해 / 이 앱을 씁니다.

---

## 👥 팀원 소개

| 역할 | 이름 | 학과 | 담당 페이지 |
| :--- | :--- | :--- | :--- |
| 팀장 | 이현정 | 국어교육과 | 메인 페이지 (`app.py`) |
| 팀원 | 김성범 | 노어노문학과 | 지도 위 지하철 빈칸 역 채우기 게임 + 일평균 승하차 인원 비교 차트 (`pages/1_subway_quiz.py`) |
| 팀원 | 권세인 | 윤리교육과 | 대표명소와 해당 지명 스피드 매칭 + 해당 구 위치 및 한줄소개 차트 (`pages/2_speed_matching.py`) |
| 팀원 | 최승원 | 고고학과 | 플레이어의 거주 유형별(부산/타지역) 평균 점수 및 소요시간 비교 차트 (`pages/3_play_analysis.py`) |

---

## 🗂️ 폴더 구조

```text
team_project_templet/
├── app.py                  # 메인 페이지 및 전체 페이지 네비게이션
├── requirements.txt        # 필요한 파이썬 패키지 목록
├── README.md               # 프로젝트 소개 및 실행 안내
├── data/                   # CSV 데이터 폴더
│   ├── busan_subway.csv
│   └── 부산관광공사_비짓부산패스_관광지_여행일정_20230118.csv
└── pages/                  # 세부 기능 페이지
    ├── 1_subway_quiz.py    # 1. 부산 지하철 빈칸 역 채우기
    ├── 2_speed_matching.py # 2. 부산 대표명소 및 지명 스피드 매칭
    └── 3_play_analysis.py  # 3. 분석 그래프 (거주 유형별 게임기록 분석)
```

---

## ⚙️ 설치 및 실행 방법

### 1. 저장소 복제 및 폴더 이동
```bash
git clone https://github.com/<본인아이디>/<저장소이름>.git
cd <저장소이름>
```

### 2. 가상환경 생성 및 활성화 (Windows PowerShell 기준)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. 패키지 설치 (`requirements.txt`)
```bash
pip install -r requirements.txt
```

### 4. 앱 실행
```bash
streamlit run app.py
```

---

## 📦 설치 패키지 (`requirements.txt`)

```text
streamlit>=1.36.0
pandas>=2.0.0
plotly>=5.18.0
```

---

## 📚 데이터 출처
- 부산관광공사 비짓부산패스 관광지 여행일정 · 공공데이터포털 (2026년 11월 내려받음)
- 부산 지하철 탑승객수 · 공공데이터포털 (2026년 11월 내려받음)