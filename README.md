# ClimateSync – Weather Intelligence

A beginner-friendly Python + Flask weather application that uses the OpenWeather API to show current weather and a five-day outlook.

## Features
- Search for a city anywhere in the world.
- Current temperature, feels-like temperature and weather description.
- Humidity, wind speed, pressure and visibility.
- Five-day forecast built from OpenWeather's 5-day / 3-hour forecast data.
- Loading feedback and clear handling for invalid cities, missing/invalid API keys, request limits, timeouts and connection problems.
- Responsive web interface.

## Requirements
- Python 3.9 or newer
- Internet connection
- OpenWeather API key

## Setup on Windows

1. Extract the ZIP and open the `ClimateSync` folder in VS Code.
2. Open the VS Code terminal (`Terminal > New Terminal`).
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt and run:
   ```cmd
   .venv\Scripts\activate.bat
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Get an API key:
   - Create/sign in to an account at https://openweathermap.org/
   - Open your API keys page and copy your key.
   - New keys may take some time to become active.

6. Create a file named `.env` in the same folder as `app.py`. Copy this line into it and replace the value:

   ```env
   OPENWEATHER_API_KEY=your_actual_key_here
   ```

   Do not share your API key or upload `.env` to GitHub. The `.env` file is already ignored by Git.

7. Start the app:

   ```bash
   python app.py
   ```

8. Open `http://127.0.0.1:5000` in your browser.

## How it works
1. The user enters a city in the web interface.
2. JavaScript sends the city to the Flask backend.
3. Flask calls the OpenWeather Geocoding API to get latitude and longitude.
4. Flask requests current weather and five-day / three-hour forecast data.
5. Python processes the forecast records into daily minimum and maximum temperatures.
6. The backend returns JSON and JavaScript updates the page.

## Project structure

```text
ClimateSync/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── app.js
    └── style.css
```

## Troubleshooting
- **API key missing:** confirm that `.env` is in the same folder as `app.py`.
- **401 / invalid key:** check the key and allow time for a newly created key to activate.
- **City not found:** check spelling or try a nearby major city.
- **Connection error:** check your internet connection.
- **Module not found:** activate the virtual environment and run `python -m pip install -r requirements.txt` again.

## APIs and attribution
- OpenWeather Geocoding API
- OpenWeather Current Weather API
- OpenWeather 5 Day / 3 Hour Forecast API

Weather data is provided by OpenWeather. Keep the attribution visible in the app when publishing or demonstrating it.

## Resume description (use after you have run and tested it)

**ClimateSync – Weather Intelligence | Python, Flask, REST API, HTML, CSS, JavaScript**
- Developed a responsive weather application using Python Flask and the OpenWeather API to retrieve real-time weather conditions.
- Integrated geocoding and weather endpoints to display current conditions and a five-day forecast for searched locations.
- Processed forecast JSON data and implemented error handling for invalid locations, API failures, timeouts and network issues.

## Interview explanation
"ClimateSync is a weather web application I built using Python and Flask. When a user searches for a city, the Flask backend first uses the OpenWeather Geocoding API to get its coordinates. It then calls the current weather and forecast endpoints. I process the JSON response in Python and send the required values to the frontend, where JavaScript displays the weather details. I also added error handling for invalid cities, API key problems and network failures."

Be ready to explain the code and demonstrate a working search before listing this project as completed on your resume.
