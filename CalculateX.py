#Follow The Following Instructions To Run The Program
#Download CalculateX.py https://calculatex.tiiny.site/CalculateX.py Follow The Following Instructions To Run The Program go to File Explorer and right click on the file and select "Open with" then select "Python" or "Python 3" depending on your installation. If you don't have Python installed, download it from https://www.python.org/downloads/ and install it before running the program.
import json
import difflib
import math
import urllib.error
import urllib.parse
import urllib.request
import os
from pathlib import Path
from datetime import datetime, timedelta


LENGTH_TO_CENTIMETERS = {
    "m": 100,
    "km": 100000,
    "cm": 1,
    "mm": 0.1,
    "mi": 160934.4,
    "ft": 30.48,
    "in": 2.54,
    "yd": 91.44,
    "nm": 185200,
    "micron": 0.0001,
    "angstrom": 1e-8,
    "lightyear": 9.461e+17,
    "parsec": 3.086e+18,
    "nanometer": 1e-9,
}

WEIGHT_TO_KG = {
    "kg": 1,
    "g": 0.001,
    "lb": 0.45359237,
    "oz": 0.028349523125,
}

TEMPERATURE_UNITS = ("c", "f", "k")

PRESSURE_TO_PA = {
    "pa": 1,
    "kpa": 1000,
    "bar": 100000,
    "atm": 101325,
    "psi": 6894.757293,
    "torr": 133.322368,
}

CURRENCY_TO_USD = {
    "usd": 1,
    "eur": 1.09,
    "inr": 0.012,
    "gbp": 1.27,
    "jpy": 0.0067,
    "aud": 0.66,
    "cad": 0.74,
    "sek": 0.095,
    "nok": 0.094,
    "dkk": 0.146,
    "chf": 1.12,
    "cny": 0.14,
    "nzd": 0.61,
    "sgd": 0.74,
    "zar": 0.053,
    "brl": 0.20,
    "mxn": 0.059,
    "som": 12136.94,
    "uah": 44.91,
}

USER_LOCATION_REFERENCE = "Helsingborg"

LOCATION_CACHE_FILE = Path.home() / ".location_cache.json"
LOCATION_CACHE_EXPIRY_HOURS = 24

GEOLOCATION_APIS = [
    "https://ipapi.co/json/",
    "https://ip-api.com/json/",
    "https://geoip-db.com/json/",
]

KNOWN_CITY_COORDINATES = {
    "stockholm": (59.3293, 18.0686),
    "helsingborg": (56.0465, 12.6945),
    "gothenburg": (57.7089, 11.9746),
    "malmo": (55.6050, 13.0038),
    "copenhagen": (55.6761, 12.5683),
    "oslo": (59.9139, 10.7522),
    "london": (51.5074, -0.1278),
    "paris": (48.8566, 2.3522),
    "berlin": (52.5200, 13.4050),
    "madrid": (40.4168, -3.7038),
    "barcelona": (41.3874, 2.1686),
    "amsterdam": (52.3676, 4.9041),
    "rome": (41.9028, 12.4964),
    "vienna": (48.2082, 16.3738),
    "prague": (50.0755, 14.4378),
    "new york": (40.7128, -74.0060),
    "los angeles": (34.0522, -118.2437),
    "chicago": (41.8781, -87.6298),
    "toronto": (43.6532, -79.3832),
    "mexico city": (19.4326, -99.1332),
    "sao paulo": (-23.5505, -46.6333),
    "buenos aires": (-34.6037, -58.3816),
    "tokyo": (35.6762, 139.6503),
    "seoul": (37.5665, 126.9780),
    "beijing": (39.9042, 116.4074),
    "singapore": (1.3521, 103.8198),
    "bangkok": (13.7563, 100.5018),
    "mumbai": (19.0760, 72.8777),
    "delhi": (28.7041, 77.1025),
    "dubai": (25.2048, 55.2708),
    "doha": (25.2854, 51.5310),
    "sydney": (-33.8688, 151.2093),
    "melbourne": (-37.8136, 144.9631),
    "auckland": (-36.8509, 174.7645),
    "cape town": (-33.9249, 18.4241),
    "nairobi": (-1.2921, 36.8219),
}

CITY_NAME_ALIASES = {
    "new dehli": "Delhi",
    "dehli": "Delhi",
    "new delhi": "Delhi",
    "helsinborg": "Helsingborg",
    "goteborg": "Gothenburg",
}


def convert_length(value, from_unit, to_unit):
    meters = value * LENGTH_TO_CENTIMETERS[from_unit]
    return meters / LENGTH_TO_CENTIMETERS[to_unit]


def convert_weight(value, from_unit, to_unit):
    kilograms = value * WEIGHT_TO_KG[from_unit]
    return kilograms / WEIGHT_TO_KG[to_unit]


def to_celsius(value, unit):
    if unit == "c":
        return value
    if unit == "f":
        return (value - 32) * 5 / 9
    return value - 273.15


def from_celsius(value, unit):
    if unit == "c":
        return value
    if unit == "f":
        return (value * 9 / 5) + 32
    return value + 273.15


def convert_temperature(value, from_unit, to_unit):
    celsius = to_celsius(value, from_unit)
    return from_celsius(celsius, to_unit)


def convert_currency(value, from_unit, to_unit):
    usd_value = value * CURRENCY_TO_USD[from_unit]
    return usd_value / CURRENCY_TO_USD[to_unit]


def convert_pressure(value, from_unit, to_unit):
    pascals = value * PRESSURE_TO_PA[from_unit]
    return pascals / PRESSURE_TO_PA[to_unit]


def fetch_weather_data(location_query):
    safe_city = urllib.parse.quote(location_query)
    url = f"https://wttr.in/{safe_city}?format=j1"
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

    try:
        with urllib.request.urlopen(request, timeout=8) as response:
            payload = response.read().decode("utf-8")
        return json.loads(payload)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def extract_coordinates(weather_data):
    nearest_area = weather_data.get("nearest_area", [{}])[0]
    latitude_text = nearest_area.get("latitude")
    longitude_text = nearest_area.get("longitude")
    if latitude_text is None or longitude_text is None:
        return None

    try:
        latitude_value = float(latitude_text)
        longitude_value = float(longitude_text)
        return latitude_value, longitude_value
    except ValueError:
        return None


def extract_location_text(weather_data):
    nearest_area = weather_data.get("nearest_area", [{}])[0]
    area_name = nearest_area.get("areaName", [{}])[0].get("value", "Unknown area")
    region_name = nearest_area.get("region", [{}])[0].get("value", "Unknown region")
    country_name = nearest_area.get("country", [{}])[0].get("value", "Unknown country")
    return f"{area_name}, {region_name}, {country_name}"


def get_known_city_coordinates(city_name):
    return KNOWN_CITY_COORDINATES.get(city_name.strip().lower())


def normalize_city_name(city_name):
    cleaned_city = city_name.strip()
    if not cleaned_city:
        return cleaned_city, False

    city_key = cleaned_city.lower()

    if city_key in CITY_NAME_ALIASES:
        return CITY_NAME_ALIASES[city_key], True

    if city_key in KNOWN_CITY_COORDINATES:
        return cleaned_city, False

    close_matches = difflib.get_close_matches(city_key, KNOWN_CITY_COORDINATES.keys(), n=1, cutoff=0.8)
    if close_matches:
        corrected_city = close_matches[0].title()
        return corrected_city, True

    return cleaned_city, False


def load_location_cache():
    """Load cached location data if it exists and is not expired."""
    if LOCATION_CACHE_FILE.exists():
        try:
            with open(LOCATION_CACHE_FILE, "r") as cache_file:
                cache_data = json.load(cache_file)
            
            cache_time = datetime.fromisoformat(cache_data.get("timestamp", ""))
            if datetime.now() - cache_time < timedelta(hours=LOCATION_CACHE_EXPIRY_HOURS):
                return cache_data.get("location_data")
        except (json.JSONDecodeError, ValueError, KeyError):
            pass
    return None


def save_location_cache(location_data):
    """Save location data to cache with timestamp."""
    try:
        cache_data = {
            "timestamp": datetime.now().isoformat(),
            "location_data": location_data
        }
        with open(LOCATION_CACHE_FILE, "w") as cache_file:
            json.dump(cache_data, cache_file)
    except Exception:
        pass  # Silent fail if cache can't be saved


def detect_location_by_ip():
    """Detect user location using IP geolocation with multiple API fallbacks."""
    cached_location = load_location_cache()
    if cached_location:
        return cached_location, "cached"
    
    for api_url in GEOLOCATION_APIS:
        try:
            request = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(request, timeout=5) as response:
                data = json.loads(response.read().decode("utf-8"))
            
            # Extract location data (API responses vary)
            city = data.get("city") or data.get("name") or "Unknown"
            country = data.get("country_name") or data.get("country") or "Unknown"
            latitude = data.get("latitude") or data.get("lat")
            longitude = data.get("longitude") or data.get("lon")
            
            if latitude is not None and longitude is not None:
                location_data = {
                    "city": city,
                    "country": country,
                    "latitude": float(latitude),
                    "longitude": float(longitude),
                    "detected_by": f"IP geolocation ({api_url.split('/')[2]})"
                }
                save_location_cache(location_data)
                return location_data, "ip_detected"
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError):
            continue
    
    return None, "failed"


def get_accurate_coordinates(city_name, weather_data=None):
    """Get accurate coordinates from known cities or weather API data."""
    known_coords = get_known_city_coordinates(city_name)
    if known_coords:
        return known_coords, "known_city_database"
    
    if weather_data:
        coords = extract_coordinates(weather_data)
        if coords:
            return coords, "weather_api"
    
    return None, "not_found"


def calculate_distance_kilometers(start_coordinates, end_coordinates):
    start_latitude, start_longitude = start_coordinates
    end_latitude, end_longitude = end_coordinates

    latitude_difference = math.radians(end_latitude - start_latitude)
    longitude_difference = math.radians(end_longitude - start_longitude)

    start_latitude_radians = math.radians(start_latitude)
    end_latitude_radians = math.radians(end_latitude)

    haversine_value = (
        math.sin(latitude_difference / 2) ** 2
        + math.cos(start_latitude_radians)
        * math.cos(end_latitude_radians)
        * math.sin(longitude_difference / 2) ** 2
    )

    earth_radius_kilometers = 6371
    arc_value = 2 * math.atan2(math.sqrt(haversine_value), math.sqrt(1 - haversine_value))
    return earth_radius_kilometers * arc_value


def format_duration_from_hours(total_hours):
    whole_hours = int(total_hours)
    remaining_minutes = int(round((total_hours - whole_hours) * 60))

    if remaining_minutes == 60:
        whole_hours += 1
        remaining_minutes = 0

    if whole_hours == 0:
        return f"{remaining_minutes} minutes"
    if remaining_minutes == 0:
        return f"{whole_hours} hours"
    return f"{whole_hours} hours and {remaining_minutes} minutes"


def estimate_travel_times(distance_kilometers):
    average_car_speed_kmh = 80
    average_train_speed_kmh = 120
    average_flight_speed_kmh = 800
    average_ship_speed_kmh = 35
    average_bicycle_speed_kmh = 15
    average_walking_speed_kmh = 5

    car_time = format_duration_from_hours(distance_kilometers / average_car_speed_kmh)
    train_time = format_duration_from_hours(distance_kilometers / average_train_speed_kmh)
    flight_time = format_duration_from_hours(distance_kilometers / average_flight_speed_kmh)
    ship_time = format_duration_from_hours(distance_kilometers / average_ship_speed_kmh)
    bicycle_time = format_duration_from_hours(distance_kilometers / average_bicycle_speed_kmh)
    walking_time = format_duration_from_hours(distance_kilometers / average_walking_speed_kmh)

    return {
        "car": car_time,
        "train": train_time,
        "flight": flight_time,
        "ship time": ship_time,
        "bicycle time": bicycle_time,
        "walking time": walking_time,
    }


def get_current_weather(city):
    weather_data = fetch_weather_data(city)
    if weather_data is None:
        return {
            "message": "Unable to fetch weather right now. Please check internet connection and try again.",
            "coordinates": None,
            "display_name": city.title() if city != "auto:ip" else USER_LOCATION_REFERENCE,
            "location_text": None,
        }

    current = weather_data.get("current_condition", [{}])[0]
    nearest_area = weather_data.get("nearest_area", [{}])[0]
    area_name = nearest_area.get("areaName", [{}])[0].get("value", city)
    coordinates = extract_coordinates(weather_data)
    location_text = extract_location_text(weather_data)

    temperature = current.get("temp_C", "N/A")
    feels_like = current.get("FeelsLikeC", "N/A")
    humidity = current.get("humidity", "N/A")
    description = current.get("weatherDesc", [{}])[0].get("value", "N/A")

    if temperature != "N/A" and feels_like != "N/A":
        try:
            temperature = float(temperature)
            feels_like = float(feels_like)
            temperature_fahrenheit = (temperature * 9 / 5) + 32
            feels_fahrenheit = (feels_like * 9 / 5) + 32
            message = (
                f"Current weather in {area_name}: "
                f"{description}, {temperature:.1f} degrees Celsius ({temperature_fahrenheit:.1f} degrees Fahrenheit) "
                f"(feels like {feels_like:.1f} degrees Celsius / {feels_fahrenheit:.1f} degrees Fahrenheit), humidity {humidity}%"
            )
        except ValueError:
            message = f"Current weather in {area_name}: {description}, humidity {humidity}%"
    else:
        message = f"Current weather in {area_name}: {description}, humidity {humidity}%"

    return {
        "message": message,
        "coordinates": coordinates,
        "display_name": area_name,
        "location_text": location_text,
    }


def run_weather():
    print("\nQuick city selection:")
    cities = [
        "Stockholm", "Helsingborg", "Gothenburg", "Malmo", "Copenhagen", "Oslo",
        "London", "Paris", "Berlin", "Madrid", "Barcelona", "Amsterdam", "Rome", "Vienna", "Prague",
        "New York", "Los Angeles", "Chicago", "Toronto", "Mexico City", "Sao Paulo", "Buenos Aires",
        "Tokyo", "Seoul", "Beijing", "Singapore", "Bangkok", "Mumbai", "Delhi", "Dubai", "Doha",
        "Sydney", "Melbourne", "Auckland", "Cape Town", "Nairobi"
    ]
    for index, city_name in enumerate(cities, 1):
        print(f"{index}) {city_name}")
    print("c) Enter custom city")
    print("0) Current location (automatic detection via IP)")

    choice = input("Choose city number, 'c' for custom, or 0 for current location: ").strip().lower()

    selected_city = None
    
    if choice == "0":
        # Detect location by IP with fallback
        location_data, detection_method = detect_location_by_ip()
        if location_data:
            selected_city = location_data["city"]
            user_coords = (location_data["latitude"], location_data["longitude"])
            print(f"\n📍 Location detected via {detection_method}: {selected_city}, {location_data['country']}")
            print(f"   Coordinates: ({user_coords[0]:.4f}, {user_coords[1]:.4f})")
            
            weather_details = get_current_weather(selected_city)
            print(f"\n{weather_details['message']}")
            
            # Ask if user wants to compare with another city
            compare = input("\nCompare with another city? (y/n): ").strip().lower()
            if compare == "y":
                dest_city = input("Enter destination city: ").strip()
                if dest_city:
                    normalized_city, was_corrected = normalize_city_name(dest_city)
                    if was_corrected:
                        print(f"Using corrected city name: {normalized_city}")
                    
                    dest_weather = get_current_weather(normalized_city)
                    print(f"\n{dest_weather['message']}")
                    
                    dest_coords, coord_source = get_accurate_coordinates(normalized_city, dest_weather)
                    if user_coords and dest_coords:
                        distance_km = calculate_distance_kilometers(user_coords, dest_coords)
                        print(f"\nDistance from {selected_city} to {normalized_city}: {distance_km:.1f} km")
                        print(f"(Coordinates sourced from: {coord_source})")
                        
                        travel_times = estimate_travel_times(distance_km)
                        print(
                            "Estimated travel time: "
                            f"By car: {travel_times['car']}, "
                            f"By train: {travel_times['train']}, "
                            f"By flight: {travel_times['flight']}"
                        )
            return
        else:
            print(f"\n⚠️ Could not detect location by IP. Using default location: {USER_LOCATION_REFERENCE}")
            selected_city = USER_LOCATION_REFERENCE
    
    elif choice == "c":
        custom_city = input("Enter city name: ").strip()
        if not custom_city:
            selected_city = USER_LOCATION_REFERENCE
        else:
            normalized_city, was_corrected = normalize_city_name(custom_city)
            selected_city = normalized_city
            if was_corrected:
                print(f"Using corrected city name: {selected_city}")
    
    elif choice.isdigit() and 1 <= int(choice) <= len(cities):
        selected_city = cities[int(choice) - 1]
    
    else:
        print("Invalid choice. Using default location.")
        selected_city = USER_LOCATION_REFERENCE

    # Get weather for selected city
    if selected_city:
        weather_details = get_current_weather(selected_city)
        print(f"\n{weather_details['message']}")

        # Get user's home location
        user_location_data, user_detection_method = detect_location_by_ip()
        if user_location_data is None:
            user_location_data = {"city": USER_LOCATION_REFERENCE, "latitude": None, "longitude": None}
        
        if user_location_data.get("latitude"):
            user_coords = (user_location_data["latitude"], user_location_data["longitude"])
            print(f"\n📍 Your location: {user_location_data['city']} ({user_detection_method})")
        else:
            user_coords, _ = get_accurate_coordinates(USER_LOCATION_REFERENCE)
            if user_coords:
                print(f"📍 Your location: {USER_LOCATION_REFERENCE} (known city database)")
            else:
                user_coords = None

        # Get coordinates for selected city
        city_coords, coord_source = get_accurate_coordinates(selected_city, weather_details)
        if coord_source == "not_found" and weather_details["coordinates"]:
            city_coords = weather_details["coordinates"]
            coord_source = "weather_api"

        # Calculate and display distance
        if user_coords and city_coords:
            distance_kilometers = calculate_distance_kilometers(user_coords, city_coords)
            print(
                f"\n📍 Distance from {user_location_data.get('city', USER_LOCATION_REFERENCE)} to "
                f"{selected_city}: {distance_kilometers:.1f} km"
            )
            print(f"   (Coordinates sourced from: {coord_source})")

            travel_times = estimate_travel_times(distance_kilometers)
            print(
                "Estimated travel time: "
                f"By car: {travel_times['car']}, "
                f"By train: {travel_times['train']}, "
                f"By flight: {travel_times['flight']}"
            )
        else:
            print(f"\n⚠️ Could not calculate distance - missing accurate coordinates.")


def run_calculator():
    try:
        num1 = float(input("Enter first number: "))
    except ValueError:
        print("Invalid entry! Please enter a valid numeric value.")
        return

    operator = input("Enter operator (+, -, *, /): ").strip()
    if operator not in {"+", "-", "*", "/"}:
        print("Invalid operator! Use one of the following: +, -, *, /")
        return

    try:
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid entry! Please enter a valid numeric value.")
        return

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    else:
        if num2 == 0:
            print("Result: Error! Division by zero.")
            return
        result = num1 / num2

    print(f"Result: {result:.4f}")


def run_conversion():
    print("\nChoose conversion category:")
    print("1) Length  (m, km, cm, mm, mi, ft, in, yd, nm, micron, angstrom, lightyear, parsec, nanometer)")
    print("2) Weight  (kg, g, lb, oz)")
    print("3) Temperature (c, f, k)")
    print("4) Currency (usd, eur, inr, gbp, jpy, aud, cad, sek, nok, dkk, chf, cny, nzd, sgd, zar, brl, mxn, som, uah)")
    print("5) Pressure (pa, kpa, bar, atm, psi, torr)")

    conversion_type = input("Enter category number (1/2/3/4/5): ").strip()
    if conversion_type not in {"1", "2", "3", "4", "5"}:
        print("Invalid category selection!")
        return

    try:
        value = float(input("Enter value to convert: "))
    except ValueError:
        print("Invalid entry! Please enter a valid numeric value.")
        return

    from_unit = input("Convert from unit: ").strip().lower()
    to_unit = input("Convert to unit: ").strip().lower()

    if conversion_type == "1":
        if from_unit not in LENGTH_TO_CENTIMETERS or to_unit not in LENGTH_TO_CENTIMETERS:
            print("Invalid length unit selection!")
            return
        converted = convert_length(value, from_unit, to_unit)
    elif conversion_type == "2":
        if from_unit not in WEIGHT_TO_KG or to_unit not in WEIGHT_TO_KG:
            print("Invalid weight unit selection!")
            return
        converted = convert_weight(value, from_unit, to_unit)
    elif conversion_type == "3":
        if from_unit not in TEMPERATURE_UNITS or to_unit not in TEMPERATURE_UNITS:
            print("Invalid temperature unit selection!")
            return
        converted = convert_temperature(value, from_unit, to_unit)
    elif conversion_type == "4":
        if from_unit not in CURRENCY_TO_USD or to_unit not in CURRENCY_TO_USD:
            print("Invalid currency unit selection!")
            return
        converted = convert_currency(value, from_unit, to_unit)
    else:
        if from_unit not in PRESSURE_TO_PA or to_unit not in PRESSURE_TO_PA:
            print("Invalid pressure unit selection!")
            return
        converted = convert_pressure(value, from_unit, to_unit)

    print(f"Result: {value:.2f} {from_unit} = {converted:.2f} {to_unit}")


def main():
    while True:
        print("\n--- CalculateX Calculator,Converter,Weather ---")
        print("1) Calculator")
        print("2) Unit Converter")
        print("3) Weather")

        mode = input("Choose application mode (1/2/3): ").strip()
        if mode not in {"1", "2", "3"}:
            print("Invalid selection! Please enter 1, 2, or 3.")
            continue

        while True:
            if mode == "1":
                run_calculator()
            elif mode == "2":
                run_conversion()
            else:
                run_weather()

            while True:
                choice = input("Continue in this category? (y=yes, m=main menu, q=quit.) : ").strip().lower()
                if choice in {"y", "m", "q"}:
                    break
                print("Please enter 'y' for yes, 'm' for main menu, or 'q' to quit.")

            if choice == "y":
                continue
            if choice == "m":
                break

            print("Goodbye 👋")
            return


if __name__ == "__main__":
    main()
