
import requests

city = "ankara"   # Beispiel-Suchbegriff

# Mehrere Treffer anfordern (z. B. 20)
geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=20&language=de&format=json"
geo_response = requests.get(geo_url).json()

# Prüfen, ob es Ergebnisse gibt
if "results" in geo_response:
    for result in geo_response["results"]:
        print(result)
else:
    print("Keine Ergebnisse gefunden.")