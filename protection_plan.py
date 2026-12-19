
def generate_protection_plan(
    location,
    crop,
    stage,
    budget,
    weather,
    risk,
    language
):
    from agent import ask_fasalrakshak

    language_instruction = {
        "English": "Write in simple English.",
        "Marathi": "सोप्या मराठी भाषेत उत्तर द्या.",
        "Hindi": "सरल हिंदी भाषा में उत्तर दें."
    }

    current = weather["current"]
    daily = weather["daily"]

    forecast = []

    for i in range(len(daily["time"])):
        forecast.append({
            "date": daily["time"][i],
            "min_temp": daily["temperature_2m_min"][i],
            "max_temp": daily["temperature_2m_max"][i],
            "rainfall": daily["precipitation_sum"][i],
            "rain_probability": daily["precipitation_probability_max"][i]
        })

    prompt = f"""
You are FasalRakshak, an agricultural crop protection planning agent.

LANGUAGE:
{language_instruction.get(language, language_instruction["English"])}

FARM DETAILS:
Location: {location["name"]}
Crop: {crop}
Growth stage: {stage}
Farmer's budget: {budget}

CURRENT WEATHER:
Temperature: {current["temperature_2m"]} °C
Humidity: {current["relative_humidity_2m"]}%
Wind: {current["wind_speed_10m"]} km/h

7-DAY FORECAST:
{forecast}

EXPERIMENTAL SCREENING:
Risk level: {risk["level"]}
Screening score: {risk["score"]}/100

IMPORTANT:
The screening score is experimental and is not a validated prediction
of crop damage or disease.

CREATE A FARMER-FRIENDLY PROTECTION PLAN WITH THESE HEADINGS:

1. FARM CONDITION SUMMARY
2. MAIN WEATHER CONCERNS
3. TOP 3 PREVENTIVE ACTIONS
4. LOW-COST SOLUTIONS WITHIN THE FARMER'S BUDGET
5. 7-DAY MONITORING CHECKLIST
6. WHEN TO CONTACT AN AGRICULTURE EXPERT

RULES:
- Use simple language.
- Give practical, affordable suggestions.
- Do not invent weather information.
- Do not guarantee crop safety or crop damage.
- Do not invent pesticide doses or chemical treatments.
- Do not recommend unnecessary purchases.
- Explain uncertainty.
- If information is insufficient, say so.
"""

    return ask_fasalrakshak(prompt)
