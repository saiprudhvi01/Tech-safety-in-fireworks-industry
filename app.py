from flask import Flask, render_template, request, jsonify
import json
from datetime import datetime

app = Flask(__name__)

class FireworksSafetySystem:
    def __init__(self):
        self.safety_rules = self.load_safety_rules()
        self.fireworks_catalog = self.load_fireworks_catalog()
    
    def load_safety_rules(self):
        return {
            "distance_rules": {
                "spectator_min_distance": {
                    "category_a": 100,  # Large display fireworks
                    "category_b": 50,   # Medium fireworks  
                    "category_c": 25,   # Small fireworks
                    "category_d": 15    # Consumer fireworks
                },
                "building_min_distance": 50,
                "vegetation_min_distance": 30,
                "power_line_min_distance": 100
            },
            "weather_rules": {
                "max_wind_speed": 30,  # km/h
                "min_visibility": 500,  # meters
                "max_humidity": 85,    # percentage
                "no_precipitation": True
            },
            "time_rules": {
                "allowed_hours": {
                    "start": "19:00",
                    "end": "23:00"
                },
                "noise_restrictions": {
                    "weekday_limit": 85,  # decibels
                    "weekend_limit": 90
                }
            },
            "operator_rules": {
                "min_age": 18,
                "required_certification": True,
                "max_consecutive_shots": 10,
                "cooldown_period": 30  # seconds
            },
            "storage_rules": {
                "max_quantity_per_area": 100,  # kg
                "temperature_range": [5, 30],   # Celsius
                "separation_distance": 3,       # meters between different types
                "fire_safety_distance": 10      # meters from ignition sources
            }
        }
    
    def load_fireworks_catalog(self):
        return {
            "category_a": {
                "name": "Large Display Fireworks",
                "effects": ["salute", "chrysanthemum", "willow", "palm", "ring"],
                "safety_attributes": {
                    "explosive_mass": "500-1000g",
                    "launch_height": "100-200m",
                    "burst_radius": "50-100m",
                    "duration": "5-15s",
                    "risk_level": "high"
                }
            },
            "category_b": {
                "name": "Medium Display Fireworks", 
                "effects": ["peony", "crossette", "diadem", "star", "comet"],
                "safety_attributes": {
                    "explosive_mass": "200-500g",
                    "launch_height": "50-100m", 
                    "burst_radius": "25-50m",
                    "duration": "3-8s",
                    "risk_level": "medium"
                }
            },
            "category_c": {
                "name": "Small Display Fireworks",
                "effects": ["fountain", "sparkler", "smoke", "small_star"],
                "safety_attributes": {
                    "explosive_mass": "50-200g",
                    "launch_height": "20-50m",
                    "burst_radius": "10-25m", 
                    "duration": "1-5s",
                    "risk_level": "low"
                }
            },
            "category_d": {
                "name": "Consumer Fireworks",
                "effects": ["ground_sparkler", "small_fountain", "popper", "snapper"],
                "safety_attributes": {
                    "explosive_mass": "5-50g",
                    "launch_height": "5-20m",
                    "burst_radius": "2-10m",
                    "duration": "0.5-3s", 
                    "risk_level": "minimal"
                }
            }
        }
    
    def validate_safety(self, assessment_data):
        violations = []
        warnings = []
        
        # Validate distance rules
        if "distances" in assessment_data:
            distances = assessment_data["distances"]
            category = assessment_data.get("firework_category", "category_d")
            
            min_spectator_dist = self.safety_rules["distance_rules"]["spectator_min_distance"][category]
            if distances.get("spectator", 0) < min_spectator_dist:
                violations.append(f"Spectator distance too close: {distances.get('spectator')}m (minimum: {min_spectator_dist}m)")
            
            if distances.get("building", 0) < self.safety_rules["distance_rules"]["building_min_distance"]:
                violations.append(f"Building distance too close: {distances.get('building')}m (minimum: {self.safety_rules['distance_rules']['building_min_distance']}m)")
            
            if distances.get("vegetation", 0) < self.safety_rules["distance_rules"]["vegetation_min_distance"]:
                warnings.append(f"Vegetation distance close: {distances.get('vegetation')}m (recommended: {self.safety_rules['distance_rules']['vegetation_min_distance']}m)")
        
        # Validate weather rules
        if "weather" in assessment_data:
            weather = assessment_data["weather"]
            
            if weather.get("wind_speed", 0) > self.safety_rules["weather_rules"]["max_wind_speed"]:
                violations.append(f"Wind speed too high: {weather.get('wind_speed')} km/h (maximum: {self.safety_rules['weather_rules']['max_wind_speed']} km/h)")
            
            if weather.get("visibility", float('inf')) < self.safety_rules["weather_rules"]["min_visibility"]:
                violations.append(f"Visibility too low: {weather.get('visibility')}m (minimum: {self.safety_rules['weather_rules']['min_visibility']}m)")
            
            if weather.get("humidity", 0) > self.safety_rules["weather_rules"]["max_humidity"]:
                warnings.append(f"High humidity: {weather.get('humidity')}% (recommended below {self.safety_rules['weather_rules']['max_humidity']}%)")
            
            if weather.get("precipitation", False):
                violations.append("Precipitation detected - fireworks display not allowed")
        
        # Validate time rules
        if "time" in assessment_data:
            time_data = assessment_data["time"]
            current_time = time_data.get("current_time", "")
            
            if current_time:
                try:
                    time_obj = datetime.strptime(current_time, "%H:%M").time()
                    start_time = datetime.strptime(self.safety_rules["time_rules"]["allowed_hours"]["start"], "%H:%M").time()
                    end_time = datetime.strptime(self.safety_rules["time_rules"]["allowed_hours"]["end"], "%H:%M").time()
                    
                    if not (start_time <= time_obj <= end_time):
                        violations.append(f"Time outside allowed hours: {current_time} (allowed: {self.safety_rules['time_rules']['allowed_hours']['start']}-{self.safety_rules['time_rules']['allowed_hours']['end']})")
                except ValueError:
                    warnings.append("Invalid time format provided")
        
        # Validate operator rules
        if "operator" in assessment_data:
            operator = assessment_data["operator"]
            
            if operator.get("age", 0) < self.safety_rules["operator_rules"]["min_age"]:
                violations.append(f"Operator too young: {operator.get('age')} years (minimum: {self.safety_rules['operator_rules']['min_age']} years)")
            
            if not operator.get("certified", False) and self.safety_rules["operator_rules"]["required_certification"]:
                violations.append("Operator lacks required certification")
        
        # Calculate safety score
        violation_count = len(violations)
        warning_count = len(warnings)
        
        # More balanced scoring: start with 100, subtract points for issues
        safety_score = 100
        
        # Deductions for violations (more serious)
        safety_score -= violation_count * 15
        
        # Deductions for warnings (less serious)
        safety_score -= warning_count * 3
        
        # Ensure score doesn't go below 0
        safety_score = max(0, safety_score)
        
        return {
            "safety_score": safety_score,
            "violations": violations,
            "warnings": warnings,
            "recommendation": self.get_recommendation(safety_score, violations)
        }
    
    def get_recommendation(self, safety_score, violations):
        if safety_score >= 85 and len(violations) == 0:
            return "SAFE - Display can proceed with standard precautions"
        elif safety_score >= 70 and len(violations) == 0:
            return "CAUTION - Display can proceed with minor precautions"
        elif safety_score >= 50:
            return "RISKY - Address violations before proceeding"
        elif safety_score >= 30:
            return "VERY RISKY - Major issues must be resolved"
        else:
            return "UNSAFE - Display should not proceed"

safety_system = FireworksSafetySystem()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/safety_assessment', methods=['POST'])
def safety_assessment():
    data = request.get_json()
    result = safety_system.validate_safety(data)
    return jsonify(result)

@app.route('/api/fireworks_catalog')
def get_fireworks_catalog():
    return jsonify(safety_system.fireworks_catalog)

@app.route('/api/safety_rules')
def get_safety_rules():
    return jsonify(safety_system.safety_rules)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
