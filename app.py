# AQI Detection System - Simple Demo

def predict_aqi(pm25, pm10):
    if pm25 < 50 and pm10 < 50:
        return "Good"
    elif pm25 < 100 and pm10 < 100:
        return "Moderate"
    else:
        return "Unhealthy"

# Sample input
pm25 = 60
pm10 = 80

result = predict_aqi(pm25, pm10)

print("Predicted AQI Level:", result)
