# 🌦️ Weather App with Live OpenWeather API

## 📌 Project Description

This project is a Python-based Weather Application that fetches real-time weather information and forecast details for any city using the OpenWeather API.

Users can enter a city name and view its current weather conditions, temperature, humidity, wind speed, and upcoming forecast.

## 🎯 Project Objectives

- Learn REST API integration using Python.
- Fetch live weather information.
- Understand JSON response parsing.
- Work with API keys securely.
- Display weather information through a command-line interface.

## 🛠️ Technologies Used

- Python 3
- Requests
- Python-dotenv
- OpenWeather API
- JSON

## ✨ Features

- Search weather by city name.
- Display current temperature in Celsius.
- Show feels-like temperature.
- Display humidity percentage.
- Show weather conditions.
- Display wind speed.
- Get the next five forecast entries.
- Handle invalid city names and API errors.

## 📂 Project Structure

```text
Python_Project_05/
│
├── weather_app.py
├── .env
├── .gitignore
├── README.md
└── screenshots/
```

**Note:** The `.env` file is stored locally and must not be uploaded to GitHub.

## ⚙️ Installation and Setup

### Step 1: Install Required Libraries

```bash
python -m pip install requests python-dotenv
```

### Step 2: Get an OpenWeather API Key

1. Create an account on OpenWeather.
2. Open the API Keys section.
3. Generate your API key.

### Step 3: Configure API Key

Create a `.env` file in the project folder.

Add:

```text
OPENWEATHER_API_KEY=your_actual_api_key
```

Replace the placeholder with your actual API key.

### Step 4: Run the Application

Open the terminal in the project folder and execute:

```bash
python weather_app.py
```

Enter a city name when prompted.

Example:

```text
Enter city name: Chennai
```

## 📊 Sample Output

```text
===== LIVE WEATHER APPLICATION =====

Enter city name: Chennai

========== WEATHER REPORT ==========

City: Chennai
Temperature: 28.87 °C
Feels Like: 32.09 °C
Humidity: 68 %
Weather: broken clouds
Wind Speed: 5.66 m/s

========== NEXT 5 FORECASTS ==========

2026-12-26 12:00:00 | 28.51 °C | broken clouds
2026-12-26 15:00:00 | 27.91 °C | overcast clouds

======================================
```

*Sample output is illustrative; live weather values change.*

## 🔐 Security

- API keys are stored in a local `.env` file.
- `.env` is included in `.gitignore`.
- Never upload or share your actual API key publicly.

## 🎓 Learning Outcomes

Through this project, I learned:

- Python REST API integration.
- Fetching live data using requests.
- JSON data handling.
- Environment variable management.
- Error handling.
- Git and GitHub project management.

## 👩‍💻 Author

GitHub: [spandana-98](https://github.com/spandana-98)

## 📜 Acknowledgement

Weather data provided by [OpenWeather](https://openweathermap.org/).