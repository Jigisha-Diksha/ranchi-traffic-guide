from flask import Flask, render_template, request, jsonify
from datetime import datetime
import random

app = Flask(__name__)

# Traffic data based on product.md
LOCATIONS = [
    "Main Road", "HEC", "Circular Road", "Kanke", "Station Road",
    "Doranda", "Ranchi University", "Morabadi", "Lalpur", "Ratu Road",
    "Albert Ekka Chowk", "Firayalal Chowk"
]

# Base travel times between locations (in minutes)
BASE_TIMES = {
    ("Main Road", "HEC"): 15,
    ("Circular Road", "Kanke"): 20,
    ("Station Road", "Doranda"): 12,
    ("Ranchi University", "Morabadi"): 18,
    ("Lalpur", "Ratu Road"): 25,
}

def get_traffic_condition(hour):
    """Determine traffic condition based on time of day"""
    if 8 <= hour < 10 or 17 <= hour < 20:
        return "Heavy", 2.5
    elif 12 <= hour < 14 or 10 <= hour < 12 or 14 <= hour < 17:
        return "Moderate", 1.5
    else:
        return "Light", 1.0

def calculate_base_time(start, end):
    """Calculate base travel time between locations"""
    # Check direct routes
    route = (start, end)
    reverse_route = (end, start)
    
    if route in BASE_TIMES:
        return BASE_TIMES[route]
    elif reverse_route in BASE_TIMES:
        return BASE_TIMES[reverse_route]
    else:
        # Estimate based on location similarity or random for demo
        return random.randint(10, 30)

@app.route('/')
def index():
    return render_template('index.html', locations=LOCATIONS)

@app.route('/estimate', methods=['POST'])
def estimate_traffic():
    data = request.json
    start_location = data.get('start')
    end_location = data.get('end')
    time_of_day = int(data.get('time'))
    
    if start_location == end_location:
        return jsonify({
            'error': 'Start and end locations cannot be the same!'
        }), 400
    
    # Get traffic condition
    condition, multiplier = get_traffic_condition(time_of_day)
    
    # Calculate travel time
    base_time = calculate_base_time(start_location, end_location)
    estimated_time = int(base_time * multiplier)
    
    # Add some randomness for realism
    estimated_time += random.randint(-2, 5)
    estimated_time = max(estimated_time, 5)  # Minimum 5 minutes
    
    return jsonify({
        'start_location': start_location,
        'end_location': end_location,
        'time_of_day': f"{time_of_day:02d}:00",
        'traffic_condition': condition,
        'estimated_time': estimated_time,
        'base_time': base_time
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)