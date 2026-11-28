import streamlit as st
import pandas as pd
st.set_page config(page_title="SARVIN - KARTHICK-algo-trading",layout="wide")
st.title("SARVIN - KARTHICK-")
st.caption("Technical analysisdahboard/Educational use")
st.sidebar.header( "Strategy settings")
ema_fast=st.sidebar.number_input"Fast EMA",value=9)
ema_slow=st.sidebar.number_input("Slow EMA", value=21)
rsi=period=st.sidebar.number_input(RSI Period", value=14)
st.subheader("Market Overview") 
col1,col2,col3=st.columns(3)
col1.metric(NIFTY50",DATA UNAVAILABLE","--")
COL2.metric(BANKNIFTY",DATA UNAVAILABLE","--")
COL3.metric(INDIAVIX",DATA UNAVAILABLE","--")
ST.warning(This initial version does not connect to live market data.")
st ssubheader(Trading strategy")
st.write(f'Fast EMA:{ema_fast}")
st.write(f"Slow EMA:{ema_slow}")
st.write(f"RSI Period:{rsi_period}")
st.markdown("---")
st.subheader("Signal Framework")
st.info("""BUY frame work:
         -Price above VWAP
         -EMA9 9 above EMA 21
         -Breakout confirmation
         -Volume confirmation
SELL framework:
-Price below VWAP
-EMA9 9 BELOW EMA 21
-Breakdown confirmation
-Volume confirmation
No live signals are generated until market datais cected."""st.bader9isManament")
st.risk=.slider(Risk per trade(%),0.5,2.0,1.0)
st.write(f"Risk per trade:{risk}%")
st.sucess(Dashboard created sucessfully!")
