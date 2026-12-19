
def calculate_crop_risk(weather, crop):
    daily = weather["daily"]

    minimum_temps = daily["temperature_2m_min"]
    rainfall = daily["precipitation_sum"]
    rain_probability = daily["precipitation_probability_max"]

    # Preliminary screening thresholds for the MVP.
    # These are NOT validated agronomic damage thresholds.
    crop_thresholds = {
        "Wheat": 5,
        "Tomato": 10,
        "Onion": 5,
        "Potato": 5,
        "Mustard": 5,
        "Other": 5
    }

    cold_threshold = crop_thresholds.get(crop, 5)

    cold_days = sum(
        1 for temp in minimum_temps
        if temp is not None and temp < cold_threshold
    )

    rainy_days = sum(
        1 for rain in rainfall
        if rain is not None and rain >= 10
    )

    wet_weather_days = sum(
        1 for probability in rain_probability
        if probability is not None and probability >= 70
    )

    # Screening score, not a probability of crop damage.
    score = 0
    score += min(cold_days * 20, 60)
    score += min(rainy_days * 10, 20)
    score += min(wet_weather_days * 5, 20)

    if score >= 50:
        level = "High"
    elif score >= 20:
        level = "Moderate"
    else:
        level = "Low"

    return {
        "level": level,
        "score": score,
        "cold_days": cold_days,
        "rainy_days": rainy_days,
        "wet_weather_days": wet_weather_days,
        "cold_threshold": cold_threshold
    }
