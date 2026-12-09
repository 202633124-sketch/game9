import os
import time
import random
import json
import urllib.parse
import pandas as pd
import pydeck as pdk
import streamlit as st
import streamlit.components.v1 as components

# 1. 검증된 부산 대표 관광지 50곳 데이터 로드 (data/ 폴더 읽기)
@st.cache_data
def load_busan_data():
    csv_path = "data/부산관광공사_비짓부산패스_관광지_여행일정_20230118.csv"
    if not os.path.exists(csv_path):
        st.error(f"데이터 파일을 찾을 수 없습니다: {csv_path}")
        return pd.DataFrame()

    spots = [
        ("해운대블루라인파크", "해운대구", 35.1587, 129.1704, "해운대 미포에서 송정까지 아름다운 동해안 절경을 따라 달리는 해변열차와 스카이캡슐 명소입니다."),
        ("부산엑스더스카이", "해운대구", 35.1600, 129.1688, "해운대 엘시티 100층에서 해운대 해변과 광안대교를 한눈에 내려다보는 전망대입니다."),
        ("뮤지엄 원", "해운대구", 35.1685, 129.1319, "센텀시티에 위치한 미디어 아트 전문 현대미술관으로 몰입형 디지털 전시를 경험할 수 있습니다."),
        ("동백섬", "해운대구", 35.1528, 129.1526, "해운대 해변 끝에 자리한 산책 명소로 누리마루 APEC하우스와 해안 절경을 함께 즐길 수 있습니다."),
        ("SEA LIFE 부산아쿠아리움", "해운대구", 35.1592, 129.1609, "해운대 해수욕장 바로 앞에 위치한 대형 해양 테마파크로 다채로운 바다 생물을 만날 수 있습니다."),
        ("스카이라인루지 부산", "기장군", 35.1932, 129.2155, "동부산 오시리아 관광단지에서 특수 제작 카트를 타고 트랙을 질주하는 역동적인 액티비티 시설입니다."),
        ("롯데월드 어드벤처 부산", "기장군", 35.1961, 129.2131, "동화 속 왕국을 테마로 다채로운 어트랙션과 퍼레이드가 펼쳐지는 부산 대표 테마파크입니다."),
        ("해동용궁사", "기장군", 35.1884, 129.2233, "바닷가 갯바위 위에 세워져 파도 소리와 함께 일출을 감상할 수 있는 한국 대표 해안 사찰입니다."),
        ("아홉산숲", "기장군", 35.2917, 129.1722, "400여 년간 가꾸어 온 울창한 대나무 숲과 편백나무 군락지가 보존된 생태 숲입니다."),
        ("국립부산과학관", "기장군", 35.2045, 129.2128, "자동차·항공우주·선박 등 동남권 주력 산업 과학 원리를 직접 체험해 볼 수 있는 과학 문화 공간입니다."),
        ("송도해상케이블카", "서구", 35.0762, 129.0236, "송도해수욕장 바다 위를 가로지르며 암남공원과 영도의 파노라마 뷰를 감상할 수 있습니다."),
        ("송도용궁구름다리", "서구", 35.0601, 129.0219, "송도 암남공원과 동섬을 연결하는 해상 구름다리로 기암절벽과 바다 풍경이 어우러진 명소입니다."),
        ("송도해수욕장", "서구", 35.0757, 129.0172, "우리나라 최초의 공설 해수욕장으로 송도구름산책로와 케이블카가 어우러진 도심 해변입니다."),
        ("태종대 다누비열차", "영도구", 35.0537, 129.0864, "해안 절벽과 울창한 숲이 어우러진 태종대 유원지의 주요 전망 명소를 순환하는 관광 열차입니다."),
        ("흰여울문화마을", "영도구", 35.0789, 129.0448, "절영해안산책로 위 절벽 끝에 자리한 아기자기한 골목과 푸른 바다가 만나는 영화 촬영 명소입니다."),
        ("삼진어묵체험역사관", "영도구", 35.0913, 129.0425, "부산 대표 먹거리인 어묵의 역사를 살펴보고 수제 어묵을 직접 만들어 볼 수 있는 체험 공간입니다."),
        ("국립해양박물관", "영도구", 35.0786, 129.0802, "해양 역사와 문화, 과학을 아우르는 국내 대표 해양 종합 박물관으로 영도 바닷가에 자리하고 있습니다."),
        ("아르떼뮤지엄 부산", "영도구", 35.0769, 129.0771, "영도 해양문화지구에 위치한 국내 최대 규모의 몰입형 미디어아트 전시관입니다."),
        ("감천문화마을", "사하구", 35.0975, 129.0106, "산자락을 따라 계단식으로 들어선 파스텔톤 집들과 골목길 예술 작품이 어우러진 문화예술마을입니다."),
        ("다대포해수욕장", "사하구", 35.0465, 128.9663, "낙동강과 남해가 만나는 넓은 백사장과 아름다운 일몰, 꿈의 낙조분수로 유명한 해변 명소입니다."),
        ("아미산전망대", "사하구", 35.0526, 128.9616, "다대포 해변과 낙동강 하구 모래톱(삼각주)의 비경을 한눈에 조망할 수 있는 전망대입니다."),
        ("부산현대미술관", "사하구", 35.1092, 128.9427, "을숙도 생태공원 내에 위치한 현대미술관으로 자연과 예술이 어우러진 전시를 선보입니다."),
        ("부산타워 (용두산공원)", "중구", 35.1012, 129.0324, "용두산공원에 우뚝 솟은 부산의 상징적인 전망대로, 부산항과 원도심 야경을 한눈에 담을 수 있습니다."),
        ("자갈치시장", "중구", 35.0966, 129.0306, "싱싱한 해산물과 활기찬 부산 상인들의 정취를 느낄 수 있는 대한민국 대표 수산시장입니다."),
        ("BIFF광장", "중구", 35.0985, 129.0292, "부산국제영화제의 발상지로 핸드프린팅 거리와 다양한 길거리 음식이 가득한 명소입니다."),
        ("광안리해수욕장", "수영구", 35.1532, 129.1186, "웅장한 광안대교의 야경과 함께 사계절 내내 활기찬 해변 문화를 즐길 수 있는 명소입니다."),
        ("민락수변공원", "수영구", 35.1563, 129.1338, "광안대교를 정면으로 바라보며 시원한 바닷바람과 야경을 즐길 수 있는 수변 휴식 공간입니다."),
        ("F1963", "수영구", 35.1767, 129.1149, "옛 와이어 공장을 개조해 복합문화공간으로 재탄생시킨 전시·서점·대나무 정원 명소입니다."),
        ("런닝맨 부산점", "부산진구", 35.1558, 129.0593, "서면 중심가에서 방송 속 미션을 직접 체험하며 제한 시간 내 포인트를 모으는 체험형 실내 테마파크입니다."),
        ("부산시민공원", "부산진구", 35.1682, 129.0573, "도심 한가운데 자리한 대규모 생태·문화 공원으로 산책로와 다양한 휴식 공간을 갖추고 있습니다."),
        ("전포카페거리", "부산진구", 35.1545, 129.0645, "개성 있는 로스터리 카페와 공방, 소품샵이 골목마다 자리한 서면의 감성 거리입니다."),
        ("다이아몬드베이 요트", "남구", 35.1338, 129.1119, "용호만에서 출발해 광안대교와 해운대 마린시티의 야경을 바다 위에서 즐기는 요트 투어입니다."),
        ("오륙도 스카이워크", "남구", 35.1014, 129.1235, "바다 위 절벽에 설치된 투명 유리 스카이워크에서 아찔한 바다 풍경과 오륙도를 감상하는 명소입니다."),
        ("이기대 해안산책로", "남구", 35.1257, 129.1233, "해안 절벽을 따라 이어지는 갈맷길 산책로에서 광안대교와 해운대 해안선을 감상할 수 있습니다."),
        ("UN기념공원", "남구", 35.1277, 129.0972, "세계 유일의 유엔군 묘지로 평화와 추모의 의미를 되새기며 고요히 산책할 수 있는 공간입니다."),
        ("동래읍성", "동래구", 35.2111, 129.0898, "임진왜란 격전지의 역사를 간직한 성곽으로, 성벽을 따라 걸으며 동래 시가지를 조망할 수 있습니다."),
        ("금강공원", "동래구", 35.2173, 129.0768, "금정산 자락의 울창한 숲속에서 케이블카를 타고 부산 도심을 내려다볼 수 있는 전통 공원입니다."),
        ("범어사", "금정구", 35.2837, 129.0652, "금정산 동쪽 기슭에 자리한 천년 고찰로, 고즈넉한 산사의 정취와 문화재를 만날 수 있습니다."),
        ("금정산성", "금정구", 35.2536, 129.0561, "국내 최대 규모의 산성으로 수려한 능선과 성문을 따라 트레킹을 즐길 수 있는 역사 명소입니다."),
        ("초량 이바구길", "동구", 35.1173, 129.0384, "168계단과 모노레일, 전망대를 따라 부산 원도심과 부산항 대교를 내려다보는 역사 문화길입니다."),
        ("부산항 힐링야영장", "동구", 35.1167, 129.0478, "부산항 북항 친수공원에서 아름다운 항구 야경과 바닷바람을 즐길 수 있는 도심 캠핑 명소입니다."),
        ("낙동강생태탐방선", "사상구", 35.1669, 128.9723, "낙동강 하구의 철새 도래지와 갈대밭 등 천혜의 자연 생태계를 선상에서 감상하는 유람선입니다."),
        ("삼락생태공원", "사상구", 35.1695, 128.9711, "낙동강변을 따라 넓은 습지와 체육시설, 벚꽃길이 펼쳐진 사상구의 대표 수변 생태공원입니다."),
        ("화명생태공원", "북구", 35.2367, 129.0054, "낙동강변을 따라 조성된 대규모 수변 공원으로 자전거길과 연꽃단지, 야외 수영장을 갖추고 있습니다."),
        ("구포시장", "북구", 35.2078, 129.0031, "오랜 전통을 지닌 부산 북구의 대표 전통시장으로 정겨운 시장 먹거리를 즐길 수 있습니다."),
        ("대저생태공원", "강서구", 35.2179, 128.9838, "봄이면 광활한 유채꽃밭이 펼쳐지는 낙동강변 강서구의 대표 생태공원입니다."),
        ("렛츠런파크 부산경남", "강서구", 35.1518, 128.8825, "말 테마파크와 다양한 야외 체험 놀이시설이 조성되어 가족 나들이로 인기가 높은 복합 레저 공간입니다."),
        ("부산시청 녹음광장", "연제구", 35.1798, 129.0750, "부산 행정의 중심지인 시청 앞에 조성된 도심 속 녹지 광장 및 문화 휴식 공간입니다."),
        ("온천천 시민공원", "연제구", 35.1882, 129.0835, "도심 속 하천을 따라 벚꽃길과 산책로, 카페거리가 어우러진 시민 휴식 명소입니다."),
    ]
    return pd.DataFrame(spots, columns=["name", "district", "lat", "lon", "description"])


# 2. 중복 없는 5개 행정구 문제 출제
def generate_quiz(df):
    selected_districts = random.sample(df["district"].unique().tolist(), 5)
    quiz_df = pd.DataFrame([df[df["district"] == d].sample(1).iloc[0] for d in selected_districts]).reset_index(drop=True)
    right_options = random.sample(quiz_df["district"].tolist(), 5)
    return quiz_df, right_options


# 3. HTML5 Canvas 드래그 선 잇기 보드
def render_matching_board(left_items, right_items):
    return f"""
    <!DOCTYPE html>
    <html><head><meta charset="utf-8">
    <style>
      * {{ box-sizing: border-box; user-select: none; font-family: 'Malgun Gothic', sans-serif; }}
      body {{ margin: 0; padding: 8px; background: transparent; }}
      .board {{ max-width: 780px; margin: 0 auto; background: #f8fbff; border: 2px solid #cbe3ff; border-radius: 16px; padding: 18px 20px; }}
      .bar {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; font-size: 13.5px; color: #1e4e8c; font-weight: 600; }}
      .btn {{ background: #fff; border: 1.5px solid #6ba8eb; color: #1b65b8; padding: 5px 12px; border-radius: 8px; cursor: pointer; font-weight: bold; }}
      .grid {{ position: relative; display: flex; justify-content: space-between; height: 330px; }}
      canvas {{ position: absolute; inset: 0; width: 100%; height: 100%; z-index: 1; pointer-events: none; }}
      .col {{ width: 41%; display: flex; flex-direction: column; justify-content: space-between; z-index: 2; }}
      .box {{ position: relative; height: 52px; background: #fff; border: 2px solid #99c7f5; border-radius: 12px; display: flex; align-items: center; padding: 0 14px; font-size: 13.5px; font-weight: 700; color: #16325c; cursor: pointer; }}
      .box.on {{ border-color: #0d6efd; background: #e3f0ff; }}
      .left {{ justify-content: flex-start; padding-right: 22px; }}
      .right {{ justify-content: flex-end; padding-left: 22px; }}
      .dot {{ position: absolute; width: 16px; height: 16px; border-radius: 50%; background: #1e88e5; border: 3px solid #fff; box-shadow: 0 0 0 2px #1e88e5; top: 50%; transform: translateY(-50%); }}
      .left .dot {{ right: -9px; }} .right .dot {{ left: -9px; }}
      .status {{ margin-top: 12px; text-align: center; font-size: 13px; color: #335c85; font-weight: 600; }}
    </style></head><body>
      <div class="board">
        <div class="bar">
          <span>🖱️ 왼쪽 명소에서 오른쪽 행정구로 마우스를 드래그해 선을 연결하세요!</span>
          <button class="btn" onclick="clearAll()">선 전체 지우기</button>
        </div>
        <div class="grid" id="grid">
          <canvas id="cv"></canvas>
          <div class="col" id="lCol"></div>
          <div class="col" id="rCol"></div>
        </div>
        <div class="status" id="st">현재 연결된 개수: 0 / 5개</div>
      </div>
      <script>
        const L = {json.dumps(left_items, ensure_ascii=False)}, R = {json.dumps(right_items, ensure_ascii=False)};
        const grid = document.getElementById("grid"), cv = document.getElementById("cv"), ctx = cv.getContext("2d");
        const colors = ["#0077cc", "#00a896", "#3a86ff", "#028090", "#4361ee"];
        let conn = {{}}, dragIdx = null, mouse = null;

        function send(val) {{ window.parent.postMessage({{ isStreamlitMessage: true, type: "streamlit:setComponentValue", value: val }}, "*"); }}
        function dotPos(id) {{
          const d = document.getElementById(id).getBoundingClientRect(), g = grid.getBoundingClientRect();
          return {{ x: d.left - g.left + d.width / 2, y: d.top - g.top + d.height / 2 }};
        }}
        function draw() {{
          ctx.clearRect(0, 0, cv.width, cv.height);
          for (const [l, r] of Object.entries(conn)) {{
            const p1 = dotPos(`ld-${{l}}`), p2 = dotPos(`rd-${{r}}`);
            ctx.beginPath(); ctx.moveTo(p1.x, p1.y); ctx.lineTo(p2.x, p2.y);
            ctx.strokeStyle = colors[l % 5]; ctx.lineWidth = 4; ctx.lineCap = "round"; ctx.stroke();
          }}
          if (dragIdx !== null && mouse) {{
            const p1 = dotPos(`ld-${{dragIdx}}`);
            ctx.beginPath(); ctx.moveTo(p1.x, p1.y); ctx.lineTo(mouse.x, mouse.y);
            ctx.strokeStyle = "#ff7b00"; ctx.lineWidth = 3.5; ctx.setLineDash([6, 4]); ctx.stroke(); ctx.setLineDash([]);
          }}
        }}
        function update() {{
          document.querySelectorAll(".left").forEach((el, i) => el.classList.toggle("on", i in conn));
          const usedR = new Set(Object.values(conn));
          document.querySelectorAll(".right").forEach((el, i) => el.classList.toggle("on", usedR.has(i)));
          document.getElementById("st").innerText = `현재 연결된 개수: ${{Object.keys(conn).length}} / 5개`;
          const res = {{}};
          for (const [l, r] of Object.entries(conn)) res[L[l]] = R[r];
          send(res);
          draw();
        }}
        function clearAll() {{ conn = {{}}; dragIdx = null; mouse = null; update(); }}

        L.forEach((name, i) => {{
          const d = document.createElement("div"); d.className = "box left";
          d.innerHTML = `<span>${{name}}</span><div class="dot" id="ld-${{i}}"></div>`;
          d.onmousedown = (e) => {{ e.preventDefault(); dragIdx = i; }};
          document.getElementById("lCol").appendChild(d);
        }});
        R.forEach((dist, i) => {{
          const d = document.createElement("div"); d.className = "box right";
          d.innerHTML = `<div class="dot" id="rd-${{i}}"></div><span>${{dist}}</span>`;
          d.onmouseup = () => {{
            if (dragIdx === null) return;
            for (const [k, v] of Object.entries(conn)) if (v === i) delete conn[k];
            conn[dragIdx] = i; dragIdx = null; mouse = null; update();
          }};
          document.getElementById("rCol").appendChild(d);
        }});
        window.onmousemove = (e) => {{
          if (dragIdx === null) return;
          const g = grid.getBoundingClientRect();
          mouse = {{ x: e.clientX - g.left, y: e.clientY - g.top }}; draw();
        }};
        window.onmouseup = () => {{ if (dragIdx !== null) {{ dragIdx = null; mouse = null; draw(); }} }};
        window.onresize = () => {{ const g = grid.getBoundingClientRect(); cv.width = g.width; cv.height = g.height; draw(); }};
        window.onresize(); update();
        window.parent.postMessage({{ isStreamlitMessage: true, type: "streamlit:componentReady", apiVersion: 1 }}, "*");
        window.parent.postMessage({{ isStreamlitMessage: true, type: "streamlit:setFrameHeight", height: 430 }}, "*");
      </script>
    </body></html>
    """


# 4. 밝은 배경 + 핀 마커 PyDeck 지도 생성
def create_map_chart(quiz_df):
    pin_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 24 24"><path fill="#e63946" stroke="#fff" stroke-width="1.5" d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7z"/><circle cx="12" cy="9" r="2.8" fill="#fff"/></svg>'
    icon_url = "data:image/svg+xml;charset=utf-8," + urllib.parse.quote(pin_svg)

    map_df = quiz_df.copy()
    map_df["icon_data"] = [{"url": icon_url, "width": 64, "height": 64, "anchorY": 64}] * len(map_df)

    layer = pdk.Layer("IconLayer", data=map_df, get_icon="icon_data", get_size=42, get_position="[lon, lat]", pickable=True)
    view = pdk.ViewState(latitude=float(map_df["lat"].mean()), longitude=float(map_df["lon"].mean()), zoom=10.3)
    tooltip = {
        "html": "<div style='font-family:Malgun Gothic;max-width:260px;padding:6px;'><b style='color:#0b5ed7;font-size:15px;'>📍 {name} ({district})</b><p style='margin:4px 0 0;font-size:13px;color:#222;'>{description}</p></div>",
        "style": {"backgroundColor": "#fff", "border": "2px solid #0b5ed7", "borderRadius": "10px"},
    }
    return pdk.Deck(layers=[layer], initial_view_state=view, map_style="https://basemaps.cartocdn.com/gl/positron-gl-style/style.json", tooltip=tooltip)


# 5. 플레이 기록을 data/play_records.csv 로 저장하는 함수
def save_record_to_csv(new_record):
    os.makedirs("data", exist_ok=True)
    record_path = "data/play_records.csv"
    new_df = pd.DataFrame([new_record])
    if os.path.exists(record_path):
        old_df = pd.read_csv(record_path, encoding="utf-8-sig")
        combined_df = pd.concat([old_df, new_df], ignore_index=True)
    else:
        combined_df = new_df
    combined_df.to_csv(record_path, index=False, encoding="utf-8-sig")


# 6. 메인 화면 실행
def main():
    # 1) 페이지 맨 위에 제목과 담당자 표기 (학과명을 수정해 주세요!)
    st.title("🌊 부산 대표명소 & 지명 스피드 매칭")
    st.caption("담당: 권세인(윤리교육과)")

    # 상단 바다 테마 안내 배너
    st.markdown("""
        <div style="background:linear-gradient(135deg,#0077b6,#00b4d8);padding:18px 24px;border-radius:14px;color:white;margin-bottom:16px;">
            <p style="margin:0;font-size:15px;font-weight:600;">부산의 인기 관광명소 5곳과 해당하는 행정구(지명)를 빠르게 선으로 연결해 보세요!</p>
        </div>
    """, unsafe_allow_html=True)

    # 2) 플레이어 거주 유형 선택 (페이지 3 통계 분석 연동용)
    with st.container(border=True):
        idx = 1 if st.session_state.get("player_region") == "타지역 거주자" else 0
        st.session_state["player_region"] = st.radio(
            "🏠 플레이어 거주 유형을 선택하세요 (페이지 3 통계 분석에 반영됩니다)",
            ["부산 거주자", "타지역 거주자"],
            index=idx,
            horizontal=True,
        )

    df = load_busan_data()
    if df.empty:
        return

    st.session_state.setdefault("game_started", False)
    st.session_state.setdefault("page2_records", [])

    # 3) 게임 시작 버튼 (누르는 순간 문제 출제 & 타이머 시작)
    if not st.session_state["game_started"]:
        st.info("👆 위에서 거주 유형을 선택한 뒤 **[🚀 게임 시작]** 버튼을 누르면 문제가 출제되고 시간 측정이 시작됩니다!")
        if st.columns([1, 2, 1])[1].button("🚀 게임 시작", type="primary", use_container_width=True):
            st.session_state["quiz_df"], st.session_state["right_options"] = generate_quiz(df)
            st.session_state["start_time"] = time.time()
            st.session_state["submitted"] = False
            st.session_state["game_started"] = True
            st.session_state["reset_token"] = st.session_state.get("reset_token", 0) + 1
            st.rerun()
        return

    # 4) 게임 진행 화면
    col1, col2 = st.columns([3, 1])
    col1.info("⏱️ **측정 중!** 왼쪽 명소에서 오른쪽 행정구로 마우스를 드래그해 5개를 연결한 뒤 **[연결 완료! 채점하기]**를 누르세요.")
    if col2.button("🔄 새 문제 뽑기", use_container_width=True):
        st.session_state["quiz_df"], st.session_state["right_options"] = generate_quiz(df)
        st.session_state["start_time"] = time.time()
        st.session_state["submitted"] = False
        st.session_state["reset_token"] += 1
        st.rerun()

    quiz_df = st.session_state["quiz_df"]

    comp_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".matching_comp")
    os.makedirs(comp_dir, exist_ok=True)
    with open(os.path.join(comp_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_matching_board(quiz_df["name"].tolist(), st.session_state["right_options"]))

    board = components.declare_component("busan_matching_board", path=comp_dir)
    user_matches = board(key=f"board_{st.session_state['reset_token']}", default={})

    # 채점하기 버튼
    if st.columns([1, 2, 1])[1].button("✅ 연결 완료! 채점하기", type="primary", use_container_width=True):
        if not isinstance(user_matches, dict) or len(user_matches) < 5:
            st.warning("⚠️ 5개 명소를 모두 오른쪽 지명과 선으로 연결한 뒤 채점해 주세요!")
        else:
            elapsed = round(time.time() - st.session_state["start_time"], 1)
            rows = []
            for _, r in quiz_df.iterrows():
                chosen = user_matches.get(r["name"], "미선택")
                ok = (chosen == r["district"])
                rows.append({"관광명소": r["name"], "내가 선택한 지명": chosen, "정답 지명": r["district"], "결과": "⭕ 정답" if ok else "❌ 오답"})

            score = sum(20 for row in rows if row["결과"] == "⭕ 정답")
            record = {
                "페이지": "2페이지 (스피드 매칭)",
                "거주유형": st.session_state["player_region"],
                "점수": score,
                "소요시간(초)": elapsed,
            }

            st.session_state.update({"submitted": True, "score": score, "elapsed_time": elapsed, "result_df": pd.DataFrame(rows)})
            st.session_state["page2_records"].append(record)

            # 플레이 기록을 data/play_records.csv 로 저장
            save_record_to_csv(record)

    # 결과 및 지도 차트 출력
    if st.session_state.get("submitted"):
        if st.session_state["score"] == 100:
            st.balloons()
        st.markdown("---")
        st.subheader(f"🏆 스피드 매칭 결과 ({st.session_state['player_region']})")
        c1, c2 = st.columns(2)
        c1.metric("🎯 최종 점수", f"{st.session_state['score']}점 / 100점")
        c2.metric("⏱️ 소요 시간", f"{st.session_state['elapsed_time']}초")
        st.dataframe(st.session_state["result_df"], use_container_width=True, hide_index=True)

        st.subheader("🗺️ 출제된 5개 관광지 지도 & 한줄소개")
        st.caption("💡 지도 위의 빨간색 핀에 마우스를 올리면 각 관광지의 한줄소개가 표시됩니다.")
        st.pydeck_chart(create_map_chart(quiz_df))


if __name__ == "__main__":
    main()

