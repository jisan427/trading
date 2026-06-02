import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

# অ্যাপের শিরোনাম
st.title("📊 ট্রেডিং চার্ট অ্যানালাইসিস টুল")

# ইউজার ইনপুট
ticker = st.text_input("স্টক বা ক্রিপ্টোর নাম লিখুন (যেমন: AAPL, BTC-USD):", "BTC-USD")
period = st.selectbox("সময়কাল নির্বাচন করুন:", ["1mo", "3mo", "6mo", "1y"])

# ডেটা ফেচ করা
if st.button("চার্ট দেখুন"):
    data = yf.download(ticker, period=period, interval="1d")
    
    if not data.empty:
        # ক্যান্ডেলস্টিক চার্ট তৈরি
        fig = go.Figure(data=[go.Candlestick(x=data.index,
                        open=data['Open'],
                        high=data['High'],
                        low=data['Low'],
                        close=data['Close'])])
        
        # মুভিং অ্যাভারেজ যোগ করা
        data['MA20'] = data['Close'].rolling(window=20).mean()
        fig.add_trace(go.Scatter(x=data.index, y=data['MA20'], line=dict(color='orange', width=1.5), name='20 Day MA'))

        fig.update_layout(title=f"{ticker} এর চার্ট", xaxis_rangeslider_visible=False)
        st.plotly_chart(fig)
        
        # ডেটা টেবিল দেখানো
        st.subheader("সাম্প্রতিক ডেটা:")
        st.write(data.tail())
    else:
        st.error("দুঃখিত, এই সিম্বলটি খুঁজে পাওয়া যায়নি।")