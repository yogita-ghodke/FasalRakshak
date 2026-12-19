
# FasalRakshak - AI Winter Crop Guardian

Every crop deserves protection. Every farmer deserves an early warning.

## About the Project

FasalRakshak is an AI-powered agricultural support platform designed to help farmers understand weather conditions, identify potential crop risks, and receive affordable crop protection suggestions.

The platform combines weather forecasting, experimental crop-risk screening, and an AI farming assistant to make agricultural information more accessible.

## Problem Statement

Farmers face challenges due to changing weather conditions, unexpected rainfall, and cold temperatures. Small farmers may also have limited access to timely agricultural guidance.

FasalRakshak aims to provide understandable weather information and practical preventive suggestions.

## Features

1. Farm Dashboard
   - Current temperature
   - Humidity and wind speed
   - Seven-day weather forecast

2. Weather Intelligence
   - Temperature trends
   - Rainfall forecast
   - Humidity monitoring

3. Crop Risk Analytics
   - Experimental cold-weather screening
   - Rainfall-related screening
   - Risk score visualization

4. AI Farming Assistant
   - AI-powered farming support
   - Answers to farmers' questions
   - Simple and understandable suggestions

5. AI Protection Planner
   - Personalized crop protection plans
   - Budget-aware recommendations
   - Seven-day monitoring suggestions

6. Multilingual Support
   - English
   - Marathi
   - Hindi

## Technology Stack

- Python
- Streamlit
- Strands Agents
- Groq API
- Open-Meteo API
- Pandas
- Plotly
- Git and GitHub

## Project Structure

```text
FasalRakshak/
|
|-- app.py
|-- agent.py
|-- weather.py
|-- crop_risk.py
|-- protection_plan.py
|-- translations.py
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yogita-ghodke/FasalRakshak.git
cd FasalRakshak
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it using Git Bash:

```bash
source venv/Scripts/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file in the project folder.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from https://console.groq.com/

Never upload your `.env` file to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

## AI Implementation

FasalRakshak uses Strands Agents with a Groq-hosted language model to generate farming assistance and crop protection suggestions.

Open-Meteo provides weather forecasts and location information.

The application combines farm details, weather data, and experimental screening results to generate contextual AI responses.

## Disclaimer

FasalRakshak provides informational agricultural guidance. Its experimental risk scores are not scientifically validated crop-damage predictions.

Weather forecasts may change. Farmers should consult qualified agricultural experts before making important crop treatment decisions.

## Social Impact

The project aims to make agricultural information more accessible to small farmers through affordable, understandable, and multilingual AI assistance.

## Hackathon

Built for WeMakeDevs x AWS Winter Hacks 2026.

Project: FasalRakshak - AI Winter Crop Guardian

Team: Solo Project

Developer: Yogita Ghodke
