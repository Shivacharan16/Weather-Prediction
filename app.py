import streamlit as st
import plotly.graph_objects as go
from weather_api import weather,aqi
from ai_assistant import advice

st.set_page_config(page_title="Weather Prediction App")
st.title("🌦 Weather Prediction App")

city=st.text_input("Enter city","Hyderabad")
if st.button("Get Weather"):
    data=weather(city)
    if str(data.get("cod"))!="200":
        st.error("City not found")
    else:
        temp=data["main"]["temp"]
        wind=data["wind"]["speed"]
        lat=data["coord"]["lat"]; lon=data["coord"]["lon"]
        aq=aqi(lat,lon)["list"][0]["main"]["aqi"]
        st.metric("Temperature",f"{temp} °C")
        st.metric("Wind Speed",f"{wind} m/s")
        st.metric("AQI Level (1-5)",aq)
        if temp>35: st.warning("Heat Alert")
        if aq>=4: st.error("Poor Air Quality Alert")
        fig=go.Figure(go.Bar(x=["Temp","Wind","AQI"],y=[temp,wind,aq]))
        st.plotly_chart(fig,use_container_width=True)
        st.subheader("AI Weather Assistant")
        st.write(advice(temp,aq))
