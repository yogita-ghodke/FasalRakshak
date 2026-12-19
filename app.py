
import streamlit as st
import pandas as pd
import plotly.express as px

from weather import get_coordinates, get_weather
from crop_risk import calculate_crop_risk
from translation import translate as t
from translation import CROP_NAMES, CROP_INTERNAL
from protection_plan import generate_protection_plan


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="FasalRakshak | AI Crop Guardian",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: #F5F8F4;
}

[data-testid="stSidebar"] {
    background: #123D2B;
}

[data-testid="stSidebar"] * {
    color: white;
}

.hero {
    background: linear-gradient(120deg, #164B32, #26764D);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 34px;
    color: white;
}

.hero p {
    color: #E2F2E7;
    font-size: 16px;
}

.section {
    color: #174C35;
    font-size: 23px;
    font-weight: 700;
}

.metric-card {
    background: white;
    border: 1px solid #E1EAE2;
    border-radius: 14px;
    padding: 20px;
    min-height: 105px;
}

.metric-label {
    color: #718477;
    font-size: 14px;
}

.metric-value {
    font-size: 27px;
    font-weight: bold;
    color: #174C35;
}

div[data-testid="stForm"] {
    background: white;
    border: 1px solid #E1EAE2;
    border-radius: 16px;
    padding: 22px;
}

.stButton > button {
    background: #1D754B;
    color: white;
    border-radius: 9px;
    border: none;
    min-height: 45px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #155A39;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LANGUAGE SETTINGS ----------------

LANGUAGES = {
    "English": "🇬🇧 English",
    "Marathi": "🇮🇳 मराठी",
    "Hindi": "🇮🇳 हिंदी"
}

if "app_language" not in st.session_state:
    st.session_state["app_language"] = "English"

language = st.session_state["app_language"]


# ---------------- SIDEBAR NAVIGATION ----------------

page_options = [
    "Dashboard",
    "Weather Intelligence",
    "Crop Risk Analytics",
    "AI Farming Assistant",
    "AI Protection Planner"
]

with st.sidebar:

    st.markdown("# 🌱 FasalRakshak")
    st.caption("AI Winter Crop Guardian")
    st.divider()

    language = st.selectbox(
        t(language, "language"),
        options=list(LANGUAGES.keys()),
        format_func=lambda x: LANGUAGES[x],
        key="app_language"
    )

    st.divider()

    page = st.radio(
        t(language, "navigation"),
        page_options,
        format_func=lambda x: {
            "Dashboard": t(language, "dashboard"),
            "Weather Intelligence": t(language, "weather"),
            "Crop Risk Analytics": t(language, "risk"),
            "AI Farming Assistant": t(language, "assistant"),
            "AI Protection Planner": {
                "English": "AI Protection Planner",
                "Marathi": "AI पीक संरक्षण योजना",
                "Hindi": "AI फसल सुरक्षा योजना"
            }[language]
        }[x]
    )

    st.divider()
    st.caption(t(language, "tagline"))


# ---------------- HERO SECTION ----------------

st.markdown(f"""
<div class="hero">
    <h1>{t(language, "welcome")}</h1>
    <p>{t(language, "hero")}</p>
</div>
""", unsafe_allow_html=True)


# ---------------- FARM DETAILS ----------------

st.markdown(
    f'<div class="section">{t(language, "farm_details")}</div>',
    unsafe_allow_html=True
)

st.write(t(language, "farm_description"))


STAGE_OPTIONS = {
    "English": [
        "Sowing", "Germination", "Vegetative",
        "Flowering", "Harvesting"
    ],
    "Marathi": [
        "पेरणी", "अंकुरण", "वाढीची अवस्था",
        "फुलोरा", "काढणी"
    ],
    "Hindi": [
        "बुवाई", "अंकुरण", "विकास अवस्था",
        "फूल आने की अवस्था", "कटाई"
    ]
}

INTERNAL_STAGES = [
    "Sowing", "Germination", "Vegetative",
    "Flowering", "Harvesting"
]

BUDGET_OPTIONS = {
    "English": [
        "Below ₹500",
        "₹500–₹1,000",
        "₹1,000–₹2,000",
        "Above ₹2,000"
    ],
    "Marathi": [
        "₹५०० पेक्षा कमी",
        "₹५००–₹१,०००",
        "₹१,०००–₹२,०००",
        "₹२,००० पेक्षा जास्त"
    ],
    "Hindi": [
        "₹५०० से कम",
        "₹५००–₹१,०००",
        "₹१,०००–₹२,०००",
        "₹२,००० से अधिक"
    ]
}

INTERNAL_BUDGETS = [
    "Below ₹500",
    "₹500–₹1,000",
    "₹1,000–₹2,000",
    "Above ₹2,000"
]


# ---------------- FARM INPUT FORM ----------------

with st.form("farm_details"):

    col1, col2 = st.columns(2)

    with col1:

        place = st.text_input(
            t(language, "location"),
            placeholder=t(language, "location_placeholder")
        )

        crop = st.selectbox(
            t(language, "crop"),
            CROP_INTERNAL,
            format_func=lambda x: CROP_NAMES[language][
                CROP_INTERNAL.index(x)
            ]
        )

    with col2:

        selected_stage = st.selectbox(
            t(language, "stage"),
            range(len(STAGE_OPTIONS[language])),
            format_func=lambda i: STAGE_OPTIONS[language][i]
        )

        selected_budget = st.selectbox(
            t(language, "budget"),
            range(len(BUDGET_OPTIONS[language])),
            format_func=lambda i: BUDGET_OPTIONS[language][i]
        )

    submitted = st.form_submit_button(
        t(language, "analyze"),
        use_container_width=True
    )


# ---------------- FETCH FARM WEATHER ----------------

if submitted:

    if not place.strip():

        st.error(t(language, "enter_location"))

    else:

        try:

            with st.spinner(t(language, "analyzing")):

                location = get_coordinates(place.strip())

                weather = get_weather(
                    location["latitude"],
                    location["longitude"]
                )

                risk = calculate_crop_risk(weather, crop)

                st.session_state["location"] = location
                st.session_state["weather"] = weather
                st.session_state["risk"] = risk
                st.session_state["crop"] = crop
                st.session_state["stage"] = INTERNAL_STAGES[
                    selected_stage
                ]
                st.session_state["budget"] = INTERNAL_BUDGETS[
                    selected_budget
                ]

                # Clear the previous plan when farm details change
                st.session_state.pop("protection_plan", None)

        except Exception as error:

            st.error(
                f"{t(language, 'load_error')}: {error}"
            )


# ---------------- CHECK FARM DATA ----------------

if "weather" not in st.session_state:

    st.info(t(language, "start_message"))
    st.stop()


location = st.session_state["location"]
weather = st.session_state["weather"]
risk = st.session_state["risk"]
crop = st.session_state["crop"]
stage = st.session_state["stage"]
budget = st.session_state["budget"]

current = weather["current"]
hourly = weather["hourly"]
daily = weather["daily"]


# ---------------- FARM ANALYSIS HEADER ----------------

st.divider()

st.markdown(
    f"## {t(language, 'farm_analysis')} — {location['name']}"
)

st.caption(
    f"{CROP_NAMES[language][CROP_INTERNAL.index(crop)]} | "
    f"{STAGE_OPTIONS[language][INTERNAL_STAGES.index(stage)]}"
)


# =====================================================
# 1. DASHBOARD
# =====================================================

if page == "Dashboard":

    st.markdown(f"### {t(language, 'dashboard')}")

    cols = st.columns(4)

    metrics = [
        (t(language, "temperature"),
         f"{current['temperature_2m']} °C"),

        (t(language, "feels_like"),
         f"{current['apparent_temperature']} °C"),

        (t(language, "humidity"),
         f"{current['relative_humidity_2m']}%"),

        (t(language, "wind"),
         f"{current['wind_speed_10m']} km/h")
    ]

    for col, (label, value) in zip(cols, metrics):

        with col:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    left, right = st.columns(2)

    with left:

        st.markdown(
            f"### {t(language, 'temperature_forecast')}"
        )

        temp_df = pd.DataFrame({
            "Date": daily["time"],
            "Maximum": daily["temperature_2m_max"],
            "Minimum": daily["temperature_2m_min"]
        })

        fig = px.line(
            temp_df,
            x="Date",
            y=["Maximum", "Minimum"],
            markers=True
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        st.markdown(
            f"### {t(language, 'rainfall_forecast')}"
        )

        rain_df = pd.DataFrame({
            "Date": daily["time"],
            "Rainfall": daily["precipitation_sum"]
        })

        fig = px.bar(
            rain_df,
            x="Date",
            y="Rainfall"
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown(f"### {t(language, 'crop_overview')}")

    c1, c2 = st.columns(2)

    c1.metric(
        t(language, "screening_level"),
        risk["level"]
    )

    c2.metric(
        t(language, "screening_score"),
        f"{risk['score']}/100"
    )

    st.caption(t(language, "screening_note"))


# =====================================================
# 2. WEATHER INTELLIGENCE
# =====================================================

elif page == "Weather Intelligence":

    st.markdown(f"### {t(language, 'weather_title')}")

    hourly_df = pd.DataFrame({
        "Time": hourly["time"],
        "Temperature": hourly["temperature_2m"],
        "Humidity": hourly["relative_humidity_2m"],
        "Rainfall": hourly["precipitation"]
    })

    st.markdown(
        f"#### {t(language, 'temperature_trends')}"
    )

    fig = px.line(
        hourly_df.head(48),
        x="Time",
        y="Temperature"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        f"#### {t(language, 'humidity_trends')}"
    )

    fig = px.area(
        hourly_df.head(48),
        x="Time",
        y="Humidity"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        f"#### {t(language, 'seven_day')}"
    )

    forecast_df = pd.DataFrame({
        t(language, "date"): daily["time"],
        t(language, "min_temp"): daily["temperature_2m_min"],
        t(language, "max_temp"): daily["temperature_2m_max"],
        t(language, "rainfall_axis"): daily["precipitation_sum"],
        t(language, "rain_probability"): daily[
            "precipitation_probability_max"
        ]
    })

    st.dataframe(
        forecast_df,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 3. CROP RISK ANALYTICS
# =====================================================

elif page == "Crop Risk Analytics":

    st.markdown(f"### {t(language, 'risk_title')}")

    a, b, c = st.columns(3)

    a.metric(
        t(language, "cold_days"),
        risk["cold_days"]
    )

    b.metric(
        t(language, "rainy_days"),
        risk["rainy_days"]
    )

    c.metric(
        t(language, "wet_days"),
        risk["wet_weather_days"]
    )

    st.divider()

    risk_labels = {
        "Low": t(language, "low_risk"),
        "Moderate": t(language, "moderate_risk"),
        "High": t(language, "high_risk")
    }

    if risk["level"] == "High":

        st.error(risk_labels["High"])

    elif risk["level"] == "Moderate":

        st.warning(risk_labels["Moderate"])

    else:

        st.success(risk_labels["Low"])

    st.info(
        f"{t(language, 'cold_threshold')}: "
        f"{risk['cold_threshold']}°C. "
        f"{t(language, 'threshold_note')}"
    )

    risk_df = pd.DataFrame({
        "Factor": [
            t(language, "cold_days"),
            t(language, "rainy_days"),
            t(language, "wet_days")
        ],
        "Days": [
            risk["cold_days"],
            risk["rainy_days"],
            risk["wet_weather_days"]
        ]
    })

    fig = px.bar(
        risk_df,
        x="Factor",
        y="Days",
        title=t(language, "risk_title")
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Experimental screening only. This score is not a "
        "validated prediction of crop damage or disease."
    )


# =====================================================
# 4. AI FARMING ASSISTANT
# =====================================================

elif page == "AI Farming Assistant":

    st.markdown(f"### {t(language, 'assistant_title')}")

    st.write(t(language, "hero"))

    question = st.text_area(
        t(language, "question"),
        placeholder=t(language, "question_placeholder")
    )

    if st.button(t(language, "ask_ai")):

        if not question.strip():

            st.warning(t(language, "empty_question"))

        else:

            language_instruction = {
                "English": "Respond in simple English.",
                "Marathi": "तुमचे उत्तर सोप्या आणि स्पष्ट मराठी भाषेत द्या.",
                "Hindi": "अपने जवाब सरल और स्पष्ट हिंदी भाषा में दें।"
            }

            prompt = f"""
            You are FasalRakshak, an agricultural support assistant.

            LANGUAGE:
            {language_instruction[language]}

            FARM DETAILS:
            Location: {location['name']}
            Crop: {crop}
            Growth stage: {stage}
            Protection budget: {budget}

            CURRENT WEATHER:
            Temperature: {current['temperature_2m']} °C
            Humidity: {current['relative_humidity_2m']}%
            Wind speed: {current['wind_speed_10m']} km/h

            EXPERIMENTAL SCREENING:
            Risk level: {risk['level']}
            Risk score: {risk['score']}/100

            FARMER QUESTION:
            {question}

            Give simple, practical and affordable suggestions.

            Never invent weather observations.
            Never guarantee crop safety or crop damage.
            Never provide unverified pesticide doses.
            Explain uncertainty.
            Recommend an agriculture expert for serious problems.
            """

            try:

                from agent import ask_fasalrakshak

                with st.spinner(t(language, "thinking")):

                    answer = ask_fasalrakshak(prompt)

                st.markdown(
                    f"### {t(language, 'recommendation')}"
                )

                st.write(answer)

            except Exception as error:

                st.error(
                    f"{t(language, 'ai_error')}: {error}"
                )


# =====================================================
# 5. AI PROTECTION PLANNER
# =====================================================

elif page == "AI Protection Planner":

    st.markdown("## 🌱 AI Crop Protection Planner")

    st.write(
        "Generate a personalized crop protection plan "
        "using your farm details, weather forecast and budget."
    )

    st.markdown("### Your Farm Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Crop", crop)

    with col2:
        st.metric("Growth Stage", stage)

    with col3:
        st.metric("Budget", budget)

    st.divider()

    st.markdown("### Current Farm Conditions")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Temperature",
        f"{current['temperature_2m']} °C"
    )

    c2.metric(
        "Humidity",
        f"{current['relative_humidity_2m']}%"
    )

    c3.metric(
        "Screening Level",
        risk["level"]
    )

    st.caption(
        "The risk level is experimental and should not be "
        "treated as a confirmed crop-damage prediction."
    )

    st.divider()

    st.markdown("### Generate Your AI Protection Plan")

    st.write(
        "FasalRakshak will analyze the available forecast "
        "and prepare practical suggestions for your farm."
    )

    if st.button(
        "🌾 Generate My Protection Plan",
        use_container_width=True
    ):

        try:

            with st.spinner(
                "🤖 AI is preparing your crop protection plan..."
            ):

                plan = generate_protection_plan(
                    location,
                    crop,
                    stage,
                    budget,
                    weather,
                    risk,
                    language
                )

                st.session_state["protection_plan"] = plan

        except Exception as error:

            st.error(
                f"Unable to generate protection plan: {error}"
            )

    if "protection_plan" in st.session_state:

        st.success("Your AI Protection Plan is Ready!")

        st.markdown("---")

        st.markdown("### 🌱 Your Personalized Farm Plan")

        st.markdown(
            st.session_state["protection_plan"]
        )

        st.divider()

        st.caption(
            "AI-generated guidance is informational. "
            "Verify serious crop problems and treatment decisions "
            "with a qualified local agriculture expert."
        )


# ---------------- FOOTER ----------------

st.divider()

st.caption(t(language, "footer"))
