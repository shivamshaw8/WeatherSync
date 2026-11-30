const form = document.getElementById("search-form");
const input = document.getElementById("city-input");
const button = document.getElementById("search-button");
const message = document.getElementById("message");
const content = document.getElementById("weather-content");

function setMessage(text, isError = false) {
  message.textContent = text;
  message.classList.toggle("error", isError);
}

function iconUrl(code) {
  return `https://openweathermap.org/img/wn/${code}@2x.png`;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const city = input.value.trim();
  if (!city) {
    setMessage("Please enter a city name.", true);
    return;
  }

  button.disabled = true;
  button.textContent = "Loading…";
  setMessage("Fetching the latest weather information…");
  try {
    const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    renderWeather(data);
    content.classList.remove("hidden");
    setMessage("Weather information loaded successfully.");
  } catch (error) {
    content.classList.add("hidden");
    setMessage(error.message, true);
  } finally {
    button.disabled = false;
    button.innerHTML = 'Search <span>→</span>';
  }
});

function renderWeather(data) {
  document.getElementById("location").textContent = data.location;
  document.getElementById("updated").textContent = data.updated;
  document.getElementById("temperature").textContent = data.temperature;
  document.getElementById("description").textContent = data.description;
  document.getElementById("feels-like").textContent = data.feels_like;
  document.getElementById("humidity").textContent = `${data.humidity}%`;
  document.getElementById("wind").textContent = `${data.wind} m/s`;
  document.getElementById("pressure").textContent = `${data.pressure} hPa`;
  document.getElementById("visibility").textContent = `${data.visibility} km`;

  const currentIcon = document.getElementById("current-icon");
  currentIcon.src = iconUrl(data.icon);
  currentIcon.alt = data.description;

  document.getElementById("forecast").innerHTML = data.forecast.map(day => `
    <article class="forecast-card">
      <div class="day">${day.date}</div>
      <img src="${iconUrl(day.icon)}" alt="${day.description}">
      <div class="forecast-desc">${day.description}</div>
      <strong>${day.max}°</strong><small>${day.min}°</small>
    </article>
  `).join("");
}

// Load a useful example location when the page first opens.
input.value = "Jamshedpur";
