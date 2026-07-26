import json
import urllib.request
import urllib.error
import datetime
import os

last_data = None

def weather():
    global last_data
    city = input("Enter city name:\n").strip()
    if not city:
        print("City name cannot be empty.")
        return

    url = f"https://wttr.in/{urllib.parse.quote(city)}?format=j1"
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())

        current = data['current_condition'][0]
        area = data['nearest_area'][0]['areaName'][0]['value']
        
        temp_c = current['temp_C']
        humidity = current['humidity']
        wind_kmh = current['windspeedKmph']
        condition = current['weatherDesc'][0]['value']
        
        now = datetime.datetime.now()
        fetched_at_display = now.strftime("%d-%m-%Y %I:%M %p")
        fetched_at_json = now.strftime("%Y-%m-%d %H:%M:%S")

        print("\nWeather Report")
        print(f"City: {area}")
        print(f"Temperature: {temp_c}°C")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_kmh} km/h")
        print(f"Condition: {condition}")
        print(f"Fetched At: {fetched_at_display}\n")

        last_data = {
            "type": "weather",
            "city": area,
            "temperature": int(temp_c),
            "humidity": int(humidity),
            "condition": condition,
            "time": fetched_at_json
        }

    except urllib.error.URLError as e:
        print(f"Failed to fetch weather data: {e}")
    except KeyError:
        print("Failed to parse weather data. The API might have changed or city was not found.")
    except Exception as e:
         print(f"An error occurred: {e}")

def currency():
    global last_data
    base = input("Base Currency:\n").strip().upper()
    target = input("Target Currency:\n").strip().upper()

    if not base or not target:
        print("Currency codes cannot be empty.")
        return

    url = f"https://open.er-api.com/v6/latest/{base}"
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
        
        if data.get("result") == "error":
            print(f"Error from API: {data.get('error-type')}")
            return

        rates = data.get("rates", {})
        if target not in rates:
            print(f"Target currency '{target}' not found.")
            return

        rate = rates[target]
        now = datetime.datetime.now()
        fetched_at_display = now.strftime("%d-%m-%Y %I:%M %p")
        fetched_at_json = now.strftime("%Y-%m-%d %H:%M:%S")

        print(f"\n1 {base} = {rate} {target}")
        print(f"Fetched At: {fetched_at_display}\n")

        last_data = {
            "type": "currency",
            "base": base,
            "target": target,
            "rate": rate,
            "time": fetched_at_json
        }

    except urllib.error.URLError as e:
        print(f"Failed to fetch currency data: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def save_json():
    global last_data
    if last_data is None:
        print("No recent data to save. Please fetch weather or currency first.\n")
        return
    
    try:
        with open('data.json', 'w', encoding='utf-8') as f:
            json.dump(last_data, f, indent=4)
        print("Data successfully saved to data.json.\n")
    except Exception as e:
        print(f"Failed to save data: {e}\n")

def view_json():
    if not os.path.exists('data.json'):
        print("No saved data found (data.json does not exist).\n")
        return
    
    try:
        with open('data.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        print("\nLast Saved Data")
        
        if data.get("type") == "weather":
            print("Type: Weather")
            print(f"City: {data.get('city')}")
            print(f"Temperature: {data.get('temperature')}°C")
            print(f"Saved Time: {data.get('time')[:16]}")
        elif data.get("type") == "currency":
            print("Type: Currency")
            print(f"Base: {data.get('base')}")
            print(f"Target: {data.get('target')}")
            print(f"Rate: {data.get('rate')}")
            print(f"Saved Time: {data.get('time')[:16]}")
        else:
            print("Unknown data type in JSON.")
        print()
            
    except json.JSONDecodeError:
        print("Failed to read data.json (file might be corrupted).\n")
    except Exception as e:
        print(f"An error occurred while reading the file: {e}\n")

def main_menu():
    while True:
        print("========== Data Fetcher ==========")
        print("1. Current Weather")
        print("2. Currency Exchange Rate")
        print("3. Save Result to JSON File")
        print("4. View Previous Saved Data")
        print("5. Exit")
        print("====================================")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            weather()
        elif choice == '2':
            currency()
        elif choice == '3':
            save_json()
        elif choice == '4':
            view_json()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please select from 1-5.\n")

if __name__ == "__main__":
    main_menu()