# Fireworks Safety Assessment System

A rule-based safety validation system for fireworks displays using Python Flask and lightweight packages compatible with render.com deployment.

## Features

- **Rule-Based Safety Validation**: Comprehensive safety checks based on industry standards
- **Fireworks Effects Catalog**: Detailed catalog with safety attributes for different firework categories
- **Real-time Assessment**: Instant safety scoring and recommendations
- **Weather Validation**: Checks wind speed, visibility, humidity, and precipitation
- **Distance Requirements**: Validates spectator, building, and vegetation distances
- **Time & Operator Validation**: Ensures proper timing and qualified operators
- **Responsive Web Interface**: Modern, mobile-friendly UI

## Safety Rules Implemented

### Distance Rules
- **Category A** (Large Display): 100m minimum spectator distance
- **Category B** (Medium Display): 50m minimum spectator distance  
- **Category C** (Small Display): 25m minimum spectator distance
- **Category D** (Consumer): 15m minimum spectator distance
- Building minimum distance: 50m
- Vegetation minimum distance: 30m
- Power line minimum distance: 100m

### Weather Rules
- Maximum wind speed: 30 km/h
- Minimum visibility: 500 meters
- Maximum humidity: 85%
- No precipitation allowed

### Time Rules
- Allowed hours: 19:00 - 23:00
- Weekday noise limit: 85 decibels
- Weekend noise limit: 90 decibels

### Operator Rules
- Minimum age: 18 years
- Certification required for professional displays
- Maximum consecutive shots: 10
- Cooldown period: 30 seconds

## Fireworks Categories

### Category A - Large Display Fireworks
- **Effects**: Salute, Chrysanthemum, Willow, Palm, Ring
- **Explosive Mass**: 500-1000g
- **Launch Height**: 100-200m
- **Risk Level**: High

### Category B - Medium Display Fireworks
- **Effects**: Peony, Crossette, Diadem, Star, Comet
- **Explosive Mass**: 200-500g
- **Launch Height**: 50-100m
- **Risk Level**: Medium

### Category C - Small Display Fireworks
- **Effects**: Fountain, Sparkler, Smoke, Small Star
- **Explosive Mass**: 50-200g
- **Launch Height**: 20-50m
- **Risk Level**: Low

### Category D - Consumer Fireworks
- **Effects**: Ground Sparkler, Small Fountain, Popper, Snapper
- **Explosive Mass**: 5-50g
- **Launch Height**: 5-20m
- **Risk Level**: Minimal

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to `http://localhost:5000`

## Deployment on Render.com

This application uses lightweight packages compatible with Render.com:

- **Flask 2.3.3** - Lightweight web framework
- **Jinja2 3.1.2** - Template engine
- **Werkzeug 2.3.7** - WSGI utilities

### Render.com Deployment Steps:

1. Create a new Web Service on Render.com
2. Connect your GitHub repository
3. Set the following environment variables:
   - `PYTHON_VERSION`: 3.9.0 or higher
4. Use the following build command:
   ```bash
   pip install -r requirements.txt
   ```
5. Use the following start command:
   ```bash
   python app.py
   ```

## API Endpoints

### POST /api/safety_assessment
Accepts JSON data with safety assessment parameters and returns validation results.

**Request Body:**
```json
{
  "firework_category": "category_a",
  "distances": {
    "spectator": 150,
    "building": 60,
    "vegetation": 35
  },
  "weather": {
    "wind_speed": 15,
    "visibility": 1000,
    "humidity": 70,
    "precipitation": false
  },
  "time": {
    "current_time": "20:30"
  },
  "operator": {
    "age": 25,
    "certified": true
  }
}
```

**Response:**
```json
{
  "safety_score": 85,
  "violations": [],
  "warnings": [],
  "recommendation": "SAFE - Display can proceed with standard precautions"
}
```

### GET /api/fireworks_catalog
Returns the complete fireworks effects catalog with safety attributes.

### GET /api/safety_rules
Returns all configured safety rules.

## Safety Scoring System

- **80-100 points**: SAFE - Display can proceed
- **60-79 points**: CAUTION - Address warnings before proceeding
- **40-59 points**: RISKY - Major issues must be resolved
- **0-39 points**: UNSAFE - Display should not proceed

**Score Calculation:**
- Base score: 100 points
- Each violation: -20 points
- Each warning: -5 points

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This system provides safety assessments based on industry-standard rules and should be used as a guide only. Always follow local regulations and consult with certified fireworks professionals for actual displays.
