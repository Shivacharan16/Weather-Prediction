def advice(temp,aqi):
    msg=[]
    if temp>35: msg.append("Very hot. Stay hydrated.")
    elif temp<15: msg.append("Cool weather. Carry a jacket.")
    else: msg.append("Pleasant weather.")
    if aqi>=4: msg.append("Poor air quality. Wear a mask.")
    else: msg.append("Air quality is acceptable.")
    return " ".join(msg)
