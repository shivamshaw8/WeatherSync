import os
from datetime import datetime
from flask import Flask, jsonify, render_template, request
import requests
from dotenv import load_dotenv
#load
load_dotenv()
app = Flask(__name__)
API_KEY = os.getenv("OPENWEATHER_API_KEY", "").strip()
BASE_URL = "https://api.openweathermap.org"


def api_get(path, params):
    """Call OpenWeather and convert common API/network failures into useful errors."""
    try:
        response = requests.get(
            f"{BASE_URL}{path}",
            params={**params, "appid": API_KEY},
            timeout=10
        )
        if response.status_code == 404:
            raise ValueError("Location not found. Check the city name and try again.")
        if response.status_code == 401:
            raise ValueError("The API key is invalid or not active yet. Check your .env file.")
        if response.status_code == 429:
            raise ValueError("Weather service request limit reached. Please try again later.")
        response.raise_for_status()
        return response.json()
    except requests.Timeout:
        raise ValueError("The weather service took too long to respond. Please try again.")
    except requests.ConnectionError:
        raise ValueError("Could not connect to the weather service. Check your internet connection.")
    except requests.RequestException:
        raise ValueError("Weather data is temporarily unavailable. Please try again.")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/weather")
def weather():
    city = request.args.get("city", "").strip()
    if not city:
        return jsonify({"error": "Please enter a city name."}), 400
    if not API_KEY:
        return jsonify({"error": "API key missing. Add OPENWEATHER_API_KEY to your .env file."}), 500

    try:
        # Convert the entered city into latitude/longitude using OpenWeather Geocoding.
        locations = api_get("/geo/1.0/direct", {"q": city, "limit": 1})
        if not locations:
            return jsonify({"error": "Location not found. Try a different city name."}), 404

        place = locations[0]
        lat, lon = place["lat"], place["lon"]
        current = api_get("/data/2.5/weather", {
            "lat": lat, "lon": lon, "units": "metric"
        })
        forecast = api_get("/data/2.5/forecast", {
            "lat": lat, "lon": lon, "units": "metric"
        })

        # Group 3-hour forecast records into one forecast card per day.
        daily = {}
        for item in forecast.get("list", []):
            day = datetime.fromtimestamp(item["dt"]).strftime("%Y-%m-%d")
            if day not in daily:
                daily[day] = {
                    "date": datetime.fromtimestamp(item["dt"]).strftime("%a, %d %b"),
                    "temps": [],
                    "description": item["weather"][0]["description"].title(),
                    "icon": item["weather"][0]["icon"]
                }
            daily[day]["temps"].append(item["main"]["temp"])

        daily_forecast = []
        for day in list(daily.values())[:5]:
            daily_forecast.append({
                "date": day["date"],
                "min": round(min(day["temps"])),
                "max": round(max(day["temps"])),
                "description": day["description"],
                "icon": day["icon"]
            })

        result = {
            "location": f'{place["name"]}, {place.get("state", place.get("country", ""))}'.strip(", "),
            "country": place.get("country", ""),
            "temperature": round(current["main"]["temp"]),
            "feels_like": round(current["main"]["feels_like"]),
            "description": current["weather"][0]["description"].title(),
            "icon": current["weather"][0]["icon"],
            "humidity": current["main"]["humidity"],
            "wind": round(current["wind"]["speed"], 1),
            "pressure": current["main"]["pressure"],
            "visibility": round(current.get("visibility", 0) / 1000, 1),
            "updated": datetime.fromtimestamp(current["dt"]).strftime("%I:%M %p"),
            "forecast": daily_forecast
        }
        return jsonify(result)
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except (KeyError, IndexError, TypeError):
        return jsonify({"error": "The weather service returned unexpected data. Please try again."}), 502


if __name__ == "__main__":
    app.run(debug=True)
