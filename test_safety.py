#!/usr/bin/env python3

from app import FireworksSafetySystem

# Create safety system instance
safety_system = FireworksSafetySystem()

# Test case 1: Perfect conditions
test_data_safe = {
    "firework_category": "category_d",
    "distances": {
        "spectator": 100,
        "building": 100,
        "vegetation": 50
    },
    "weather": {
        "wind_speed": 10,
        "visibility": 1000,
        "humidity": 60,
        "precipitation": False
    },
    "time": {
        "current_time": "20:00"
    },
    "operator": {
        "age": 25,
        "certified": True
    }
}

# Test case 2: Some issues
test_data_moderate = {
    "firework_category": "category_b",
    "distances": {
        "spectator": 30,  # Too close for Category B (needs 50m)
        "building": 60,
        "vegetation": 25
    },
    "weather": {
        "wind_speed": 25,
        "visibility": 600,
        "humidity": 88,  # High humidity
        "precipitation": False
    },
    "time": {
        "current_time": "20:30"
    },
    "operator": {
        "age": 20,
        "certified": True
    }
}

# Test case 3: Many violations
test_data_unsafe = {
    "firework_category": "category_a",
    "distances": {
        "spectator": 12,  # Way too close
        "building": 1,    # Way too close
        "vegetation": 1   # Way too close
    },
    "weather": {
        "wind_speed": 45,  # Too high
        "visibility": 100, # Too low
        "humidity": 90,
        "precipitation": True
    },
    "time": {
        "current_time": "11:11"  # Outside allowed hours
    },
    "operator": {
        "age": 16,  # Too young
        "certified": False
    }
}

print("=== SAFETY SYSTEM TEST ===\n")

print("Test 1 - Safe Conditions:")
result1 = safety_system.validate_safety(test_data_safe)
print(f"Score: {result1['safety_score']}")
print(f"Recommendation: {result1['recommendation']}")
print(f"Violations: {len(result1['violations'])}")
print(f"Warnings: {len(result1['warnings'])}")
if result1['violations']:
    print(f"Violations: {result1['violations']}")
if result1['warnings']:
    print(f"Warnings: {result1['warnings']}")
print()

print("Test 2 - Moderate Risk:")
result2 = safety_system.validate_safety(test_data_moderate)
print(f"Score: {result2['safety_score']}")
print(f"Recommendation: {result2['recommendation']}")
print(f"Violations: {len(result2['violations'])}")
print(f"Warnings: {len(result2['warnings'])}")
if result2['violations']:
    print(f"Violations: {result2['violations']}")
if result2['warnings']:
    print(f"Warnings: {result2['warnings']}")
print()

print("Test 3 - Unsafe Conditions:")
result3 = safety_system.validate_safety(test_data_unsafe)
print(f"Score: {result3['safety_score']}")
print(f"Recommendation: {result3['recommendation']}")
print(f"Violations: {len(result3['violations'])}")
print(f"Warnings: {len(result3['warnings'])}")
if result3['violations']:
    print(f"Violations: {result3['violations']}")
if result3['warnings']:
    print(f"Warnings: {result3['warnings']}")
