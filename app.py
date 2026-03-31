import streamlit as st
import pandas as pd

# --- 設定 ---
SHEET_URL = "YOUR_SHEET_URL_HERE" # ここを君のURLに書き換えろ

# --- データ取得 ---
@st.cache_data(ttl=600)
def load_data():
    return pd.read_csv(SHEET_URL)

# --- UI ---
st.set_page_config(page_title="プロセカ・ボーダー予測", layout="wide")
st.title("📊 Project Sekai Strategic Observer")

df = load_data()

# 統合マスターレポートの係数
COEFFS = {
    "unit": {"ニーゴ": 1.34, "ワンダショ": 1.25, "ビビバス": 1.15, "モモジャン": 1.03, "レオニ": 0.97, "混合": 1.16},
    "char": {"暁山瑞希": 1.33, "東雲絵名": 1.29, "宵崎奏": 1.26, "神代類": 1.28, "朝比奈まふゆ": 1.22, "天馬司": 1.24, "花里みのり": 1.11, "その他": 1.08},
    "gacha": {"恒常": 0.99, "期間限定": 1.18, "カラフェス": 1.34},
    "event_type": {"マラソン": 1.04, "チアフル": 1.10, "ワールドリンク": 1.43},
    "attribute": {"クール": 1.09, "ハッピー": 1.07, "ミステリアス": 1.13, "キュート": 1.04, "ピュア": 1.00},
    "schedule": {False: 0.99, True: 1.13}
}

# 予測UI
with st.sidebar:
    st.header("条件設定")
    u = st.selectbox("ユニット", list(COEFFS["unit"].keys()))
    c = st.selectbox("バナー", list(COEFFS["char"].keys()))
    g = st.selectbox("ガチャ", list(COEFFS["gacha"].keys()))
    e = st.selectbox("形式", list(COEFFS["event_type"].keys()))
    a = st.selectbox("属性", list(COEFFS["attribute"].keys()))
    s = st.checkbox("最終日が休日・祝日")

# 予測計算
mult = COEFFS["unit"][u] * COEFFS["char"][c] * COEFFS["gacha"][g] * COEFFS["event_type"][e] * COEFFS["attribute"][a] * COEFFS["schedule"][s]

st.metric("算出倍率", f"x{mult:.3f}")
base = st.number_input("基準100位ボーダー (Pt)", value=50000000)
st.subheader(f"予測着地ポイント: {int(base * mult):,} Pt")

st.write("### 蓄積データ（スプレッドシート）")
st.dataframe(df)