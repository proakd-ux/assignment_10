import streamlit as st
import pandas as pd
import numpy as np

st.title("SOXL의 1년간의 변화")         

# [텍스트]
st.header("소개")
st.write("이 대시보드는 최근 1년 동안 SOXL의 일간 종가와 등락률에 관한 내용입니다.")

# [데이터]
st.header("데이터")
file_path = r"C:\Users\proak\OneDrive\바탕 화면\SOXL 과거 데이터.csv"
df = pd.read_csv(file_path, encoding='utf-8')
st.dataframe(df)

st.header("날짜별 상세 조회")

분석_지표 = st.sidebar.radio(
    "분석할 지표를 선택하세요",
    ("주식 가격 (종가)", "등락률 (변동 %)")
)

선택_날짜 = st.selectbox("조회할 날짜를 선택하세요", df["날짜"])

selected_row = df[df["날짜"] == 선택_날짜].iloc[0]

col1, col2 = st.columns(2)
col1.metric(label="선택일 종가", value=f"${selected_row['종가']}")
col2.metric(label="일간 변동률", value=selected_row["변동 %"])

st.header(f" {분석_지표} 추이 분석")

chart_df = df.set_index("날짜")

if 분석_지표 == "주식 가격 (종가)":
    st.line_chart(chart_df["종가"])
    st.caption("최근 1년 동안의 SOXL 종가 흐름을 보여주는 선 그래프입니다.")

elif 분석_지표 == "등락률 (변동 %)":
    df["변동_수치"] = df["변동 %"].astype(str).str.replace('%', '', regex=False).str.strip()
    df["변동_수치"] = pd.to_numeric(df["변동_수치"], errors='coerce')

    tmp_df = df.set_index("날짜")
    st.line_chart(tmp_df["변동_수치"])
    st.caption("일간 등락률의 변동성을 보여주는 선 그래프입니다.")
