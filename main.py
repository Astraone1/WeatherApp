import tkinter as tk
import requests

def get_weather():
    city = input_field.get().strip()
    if city == '':
        result_label.config(text="Bitte eine Stadt eingeben")
        return

    # --- Schritt 1: Stadt -> Koordinaten (Geocoding API) ---
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=de&format=json"
    geo_response = requests.get(geo_url).json()

    if "results" not in geo_response:
        result_label.config(text="Stadt nicht gefunden.")
        return

    lat = geo_response["results"][0]["latitude"]
    lon = geo_response["results"][0]["longitude"]
    name = geo_response["results"][0]["name"]

    # --- Schritt 2: Koordinaten → Wetterdaten (Open-Meteo) ---
    weather_url =  f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    weather_response = requests.get(weather_url).json()

    weather = weather_response["current_weather"]

    temp = weather["temperature"]
    wind = weather["windspeed"]
    direction = weather["winddirection"]
    code = weather["weathercode"]

    # einfache Beschreibung zum Weathercode
    conditions = {
        0: "Klarer Himmel",
        1: "Überwiegend klar",
        2: "Teilweise bewölkt",
        3: "Bewölkt",
        45: "Nebel",
        48: "Nebel mit Reif",
        51: "Nieselregen leicht",
        61: "Regen leicht",
        63: "Regen mäßig",
        65: "Regen stark",
    }
    desc = conditions.get(code, "Unbekanntes Wetter")

    # --- Schritt 3: Ausgabe in Tkinter ---
    result_label.config(text=(
        f"📍 Wetter in {name}:\n"
        f"🌡 Temperatur: {temp} °C\n"
        f"💨 Wind: {wind} km/h\n"
        f"🧭 Windrichtung: {direction}°\n"
        f"☁ Zustand: {desc}"

    )
    )
    input_field.delete(0, tk.END)

# --- GUI ---
root = tk.Tk()
root.title("Wetter App")
root.geometry("400x300")

title_label = tk.Label(root, text="Wetter-Suche", font=("Arial", 20))
title_label.pack(pady=10)

input_field = tk.Entry(root, font=("Arial", 14))
input_field.pack(pady=5)

search_button = tk.Button(root, text="Suchen", font=("Arial", 12), command=get_weather)
search_button.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=10)


# Enter-Taste zum Suchen
input_field.bind("<Return>", lambda event: get_weather())

root.mainloop()