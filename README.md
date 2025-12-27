# Ranchi Traffic Estimator 🚗

A simple web-based traffic estimator for Ranchi city that helps users estimate travel time and traffic conditions between different locations.

## Features

- 🎯 Select start and end locations from popular Ranchi areas
- 🕐 Choose time of day for accurate traffic predictions
- 📊 Get traffic conditions (Light/Moderate/Heavy)
- ⏱️ Estimated travel time based on real traffic patterns
- 🎨 Colorful and responsive user interface
- 📱 Mobile-friendly design

## Setup Instructions

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project files**
   ```bash
   # If you have the files, navigate to the project directory
   cd ranchi-traffic-estimator
   ```

2. **Install Flask**
   ```bash
   pip install flask
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your web browser**
   - Navigate to: `http://localhost:5000`
   - The application will be running on your local machine

### Alternative Installation (using virtual environment - recommended)

1. **Create a virtual environment**
   ```bash
   python -m venv traffic_env
   ```

2. **Activate the virtual environment**
   - On Windows:
     ```bash
     traffic_env\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source traffic_env/bin/activate
     ```

3. **Install Flask**
   ```bash
   pip install flask
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

## How to Use

1. **Select Start Location**: Choose your starting point from the dropdown
2. **Select End Location**: Choose your destination
3. **Select Time of Day**: Pick the time you plan to travel
4. **Click "Get Traffic Estimate"**: View your results!

## Locations Covered

- Main Road
- HEC (Heavy Engineering Corporation)
- Circular Road
- Kanke
- Station Road
- Doranda
- Ranchi University
- Morabadi
- Lalpur
- Ratu Road
- Albert Ekka Chowk
- Firayalal Chowk

## Traffic Patterns

The estimator uses realistic traffic patterns for Ranchi:

- **Morning Rush (8:00-10:00 AM)**: Heavy traffic
- **Evening Rush (5:00-8:00 PM)**: Heavy traffic
- **Lunch Time (12:00-2:00 PM)**: Moderate traffic
- **Other times**: Light to moderate traffic

## File Structure

```
ranchi-traffic-estimator/
├── app.py                 # Flask backend server
├── product.md            # Traffic patterns and data
├── README.md             # This file
├── templates/
│   └── index.html        # Main HTML page
├── static/
│   └── style.css         # CSS styling
└── .kiro/               # Kiro configuration directory
```

## Troubleshooting

### Common Issues

1. **Port already in use**
   - If port 5000 is busy, modify `app.py` and change the port:
   ```python
   app.run(debug=True, port=5001)  # Use a different port
   ```

2. **Flask not found**
   - Make sure Flask is installed: `pip install flask`
   - Check if you're in the correct directory

3. **Template not found**
   - Ensure the `templates/` directory exists
   - Verify `index.html` is in the `templates/` folder

### Development Mode

The application runs in debug mode by default, which means:
- Automatic reloading when files change
- Detailed error messages
- Not suitable for production use

## Hackathon Notes

This project was built for a hackathon with the following considerations:
- Simple and fast setup
- Colorful, engaging UI
- Realistic traffic data for Ranchi
- Mobile-responsive design
- Easy to demonstrate and use

## Future Enhancements

- Real-time traffic data integration
- GPS location detection
- Route optimization
- Historical traffic analysis
- Weather impact on traffic
- Public transport integration

## License

This project is open source and available for educational and hackathon purposes.

---

**Happy Coding! 🚀**