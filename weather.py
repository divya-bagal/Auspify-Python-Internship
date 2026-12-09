import tkinter as tk
from tkinter import ttk
from threading import Thread
from queue import Queue, Empty
import requests

GEO_URL = 'https://geocoding-api.open-meteo.com/v1/search'
WEATHER_URL = 'https://api.open-meteo.com/v1/forecast'


def condition(code):
    if code == 0:
        return 'Clear sky'
    if code in (1, 2, 3):
        return {1: 'Mainly clear', 2: 'Partly cloudy', 3: 'Overcast'}[code]
    if code in (45, 48):
        return 'Fog'
    if code in (51, 53, 55, 56, 57):
        return 'Drizzle'
    if code in (61, 63, 65, 66, 67):
        return 'Rain'
    if code in (71, 73, 75, 77, 85, 86):
        return 'Snow'
    if code in (80, 81, 82):
        return 'Rain showers'
    if code in (95, 96, 99):
        return 'Thunderstorm'
    return 'Unknown conditions'


def get_json(url, params):
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def fetch_weather(city):
    locations = get_json(GEO_URL, {'name': city, 'count': 1, 'language': 'en'})
    if not locations.get('results'):
        raise ValueError('City not found. Check the spelling and try again.')
    place = locations['results'][0]
    data = get_json(WEATHER_URL, {
        'latitude': place['latitude'],
        'longitude': place['longitude'],
        'current': 'temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m',
        'timezone': 'auto',
        'temperature_unit': 'celsius',
        'wind_speed_unit': 'kmh'
    })
    current = data['current']
    location = ', '.join(dict.fromkeys(place[k] for k in ('name', 'admin1', 'country') if place.get(k)))
    return (location, f"{current['temperature_2m']} °C", condition(current['weather_code']),
            f"Humidity: {current['relative_humidity_2m']}%\nWind speed: {current['wind_speed_10m']} km/h\nWeather time: {current['time'].replace('T', ' ')} (local)")


def main():
    root = tk.Tk()
    root.title('Weather Information App')
    root.geometry('440x390')
    root.minsize(350, 350)
    root.configure(bg='#eef3f8')
    results = Queue()
    city = tk.StringVar()
    location = tk.StringVar(value='Search for a city')
    temperature = tk.StringVar(value='-- °C')
    weather = tk.StringVar()
    details = tk.StringVar()
    status = tk.StringVar()

    tk.Label(root, text='Weather Information', font=('Segoe UI', 20, 'bold'), bg='#eef3f8', fg='#17324d').pack(pady=(20, 12))
    search = ttk.Frame(root, padding=4)
    search.pack(fill='x', padx=20)
    entry = ttk.Entry(search, textvariable=city, font=('Segoe UI', 12))
    entry.pack(side='left', fill='x', expand=True, padx=(0, 8))

    def worker(query):
        try:
            results.put((True, fetch_weather(query)))
        except requests.RequestException:
            results.put((False, 'Network or API error. Please try again.'))
        except ValueError as error:
            results.put((False, str(error)))
        except (KeyError, TypeError, IndexError, AttributeError):
            results.put((False, 'Unexpected weather data. Please try again.'))

    def poll():
        try:
            ok, value = results.get_nowait()
        except Empty:
            root.after(100, poll)
            return
        button.config(state='normal')
        if ok:
            location.set(value[0])
            temperature.set(value[1])
            weather.set(value[2])
            details.set(value[3])
            status.set('')
        else:
            location.set('Weather unavailable')
            temperature.set('-- °C')
            weather.set('')
            details.set('')
            status.set(value)

    def search_city(event=None):
        if str(button.cget('state')) == 'disabled':
            return
        query = city.get().strip()
        if not query:
            status.set('Please enter a city name.')
            return
        button.config(state='disabled')
        status.set('Fetching weather...')
        Thread(target=worker, args=(query,), daemon=True).start()
        root.after(100, poll)

    button = ttk.Button(search, text='Search', command=search_city)
    button.pack(side='right')
    entry.bind('<Return>', search_city)
    entry.focus_set()
    for var, size, color in [(location, 14, '#17324d'), (temperature, 34, '#1264a3'), (weather, 15, '#17324d'), (details, 11, '#334155')]:
        tk.Label(root, textvariable=var, font=('Segoe UI', size), bg='#eef3f8', fg=color, wraplength=330, justify='center').pack(pady=5)
    tk.Label(root, textvariable=status, bg='#eef3f8', fg='#a33a24', wraplength=330).pack(pady=5)
    tk.Label(root, text='Weather data: Open-Meteo (open-meteo.com)', bg='#eef3f8', fg='#475569', font=('Segoe UI', 9)).pack(side='bottom', pady=10)
    root.mainloop()


if __name__ == '__main__':
    main()
