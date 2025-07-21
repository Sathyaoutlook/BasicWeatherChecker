from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_weather_secret_key'  # CHANGE THIS TO A STRONG, RANDOM KEY

# Dummy weather data
# In a real application, you would fetch this from a weather API (e.g., OpenWeatherMap, AccuWeather)
dummy_weather_data = {
    "london": {"temperature": "15°C", "condition": "Cloudy", "humidity": "80%", "wind": "10 km/h", "icon": "cloud.png"},
    "new york": {"temperature": "22°C", "condition": "Sunny", "humidity": "60%", "wind": "15 km/h", "icon": "sun.png"},
    "paris": {"temperature": "18°C", "condition": "Partly Cloudy", "humidity": "70%", "wind": "12 km/h", "icon": "partly_cloudy.png"},
    "tokyo": {"temperature": "25°C", "condition": "Rainy", "humidity": "90%", "wind": "20 km/h", "icon": "rain.png"},
    "sydney": {"temperature": "28°C", "condition": "Sunny", "humidity": "55%", "wind": "25 km/h", "icon": "sun.png"},
    "berlin": {"temperature": "14°C", "condition": "Foggy", "humidity": "85%", "wind": "5 km/h", "icon": "fog.png"},
    "cairo": {"temperature": "35°C", "condition": "Clear", "humidity": "30%", "wind": "10 km/h", "icon": "sun.png"},
    "rio de janeiro": {"temperature": "30°C", "condition": "Sunny", "humidity": "75%", "wind": "18 km/h", "icon": "sun.png"},
    "delhi": {"temperature": "32°C", "condition": "Haze", "humidity": "70%", "wind": "10 km/h", "icon": "haze.png"},
    "chennai": {"temperature": "30°C", "condition": "Humid", "humidity": "80%", "wind": "15 km/h", "icon": "humid.png"},
}

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        city_name = request.form['city_name'].strip().lower()
        if city_name:
            if city_name in dummy_weather_data:
                return redirect(url_for('show_weather', city_name=city_name))
            else:
                flash(f"Weather data for '{city_name.title()}' not found. Please try another city.", 'danger')
                return redirect(url_for('error_page', message=f"Weather data for '{city_name.title()}' is not available in our dummy dataset."))
        else:
            flash("Please enter a city name.", 'warning')
    return render_template('home.html')

@app.route('/weather/<city_name>')
def show_weather(city_name):
    weather_info = dummy_weather_data.get(city_name.lower())
    if weather_info:
        return render_template('weather_display.html', city=city_name.title(), weather=weather_info)
    else:
        # This case should ideally be caught by the home POST route,
        # but as a fallback for direct URL access or manual typing.
        flash(f"Weather data for '{city_name.title()}' not found. Please try another city.", 'danger')
        return redirect(url_for('error_page', message=f"Weather data for '{city_name.title()}' is not available."))

@app.route('/error')
def error_page():
    message = request.args.get('message', 'An unexpected error occurred.')
    return render_template('error_page.html', error_message=message)

if __name__ == '__main__':
    app.run(debug=True, port=5008)