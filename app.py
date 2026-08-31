import streamlit as st
import plotly.graph_objects as go
from weather_api import weather, aqi, forecast
from ai_assistant import advice


def get_aqi_info(aqi):
    if aqi == 1:
        return "🟢 Good", "Air quality is excellent. Perfect for outdoor activities."
    elif aqi == 2:
        return "🟡 Fair", "Air quality is acceptable for most people."
    elif aqi == 3:
        return "🟠 Moderate", "Sensitive people should reduce outdoor activities."
    elif aqi == 4:
        return "🔴 Poor", "Avoid prolonged outdoor activities."
    else:
        return "🟣 Very Poor", "Stay indoors whenever possible."
st.set_page_config(page_title="Weather Prediction App", layout="wide")

st.title("🌧️ Weather Prediction App")

area = st.text_input("Enter Area or City", "karimnagar")

if st.button("Get Weather"):

    data = weather(area)

    if str(data.get("cod")) != "200":
        st.error("❌Area or City not found")

    else:

        # Current Weather
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind = data["wind"]["speed"]
        visibility = data["visibility"] / 1000
        description = data["weather"][0]["description"].title()

        lat = data["coord"]["lat"]
        lon = data["coord"]["lon"]

        # AQI
        aq = aqi(lat, lon)["list"][0]["main"]["aqi"]
        aqi_level, aqi_message = get_aqi_info(aq)

        # Weather Icon
        icon = data["weather"][0]["icon"]
        icon_url = f"https://openweathermap.org/img/wn/{icon}@4x.png"

        st.image(icon_url, width=100)
        st.subheader(description)

        # Metric Cards
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("🌡️ Temperature", f"{temp} °C")

        with col2:
            st.metric("🌬️ Wind Speed", f"{wind} m/s")

        with col3:
            st.metric(" Air Quality Index ", aqi_level)

        col4, col5, col6 = st.columns(3)

        with col4:
            st.metric("💧 Humidity", f"{humidity}%")

        with col5:
            st.metric("👁️ Visibility", f"{visibility} km")

        with col6:
            st.metric("🎚️ Pressure", f"{pressure} hPa")

        st.info(aqi_message)

        # Alerts
        if temp > 35:
            st.warning("🔥 Heat Alert: High temperature. Stay hydrated.")

        if aq == 3:
            st.warning("🟠 Moderate Air Quality. Sensitive people should take precautions.")
        elif aq == 4:
            st.error("🔴 Poor Air Quality. Reduce outdoor activities.")
        elif aq == 5:
            st.error("🟣 Very Poor Air Quality. Stay indoors whenever possible.")

        # Forecast
        forecast_data = forecast(area)

        times = []
        temps = []

        for item in forecast_data["list"][:8]:
            times.append(item["dt_txt"][11:16])
            temps.append(item["main"]["temp"])

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=times,
                y=temps,
                mode="lines+markers",
                line=dict(width=3),
                marker=dict(size=8),
                name="Temperature"
            )
        )

        fig.update_layout(
            title="📈 Temperature Trend (Next 24 Hours)",
            xaxis_title="Time",
            yaxis_title="Temperature (°C)"
        )

        st.plotly_chart(fig, width="stretch")

        # 3-Day Forecast
        st.subheader("📅 3-Day Weather Forecast")

        shown_dates = []

        for item in forecast_data["list"]:

            date = item["dt_txt"].split()[0]

            if "12:00:00" in item["dt_txt"] and date not in shown_dates:

                shown_dates.append(date)

                c1, c2, c3 = st.columns([1, 2, 1])

                with c1:
                    icon = item["weather"][0]["icon"]
                    st.image(
                        f"https://openweathermap.org/img/wn/{icon}@2x.png",
                        width=60,
                    )

                with c2:
                    st.write(f"### {date}")
                    st.write(item["weather"][0]["description"].title())

                with c3:
                    st.metric("🌡️ Temp", f"{item['main']['temp']}°C")

                st.divider()

            if len(shown_dates) == 3:
                break

        # AI Assistant
        st.subheader("🤖 AI Weather Assistant")
        st.write(advice(temp, aq))
