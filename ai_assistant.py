def advice(temp, aqi):
    msg = []

    # Temperature Advice
    if temp >= 40:
        msg.append("🥵 Extreme heat. Avoid going outside between 11 AM and 4 PM. Drink plenty of water.")
    elif temp >= 35:
        msg.append("☀️ Hot weather. Stay hydrated and wear light clothing.")
    elif temp <= 15:
        msg.append("🧥 Cool weather. Carry a jacket when going outside.")
    else:
        msg.append("🌤️ Pleasant weather. Great time for outdoor activities.")

    # Air Quality Advice
    if aqi == 1:
        msg.append("🟢 Air quality is excellent. Perfect for walking, jogging, or outdoor sports.")
    elif aqi == 2:
        msg.append("🟡 Air quality is fair. Safe for most outdoor activities.")
    elif aqi == 3:
        msg.append("🟠 Air quality is moderate. Sensitive people should limit prolonged outdoor activities.")
    elif aqi == 4:
        msg.append("🔴 Air quality is poor. Wear a mask and avoid outdoor exercise.")
    elif aqi == 5:
        msg.append("🟣 Air quality is very poor. Stay indoors and keep windows closed.")

    return "\n\n".join(msg)