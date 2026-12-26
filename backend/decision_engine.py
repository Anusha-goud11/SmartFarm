def irrigation_decision(sensor_data):
    """
    Decide whether irrigation is required
    based primarily on soil moisture.
    Temperature and humidity provide additional
    environmental context.
    """

    soil_moisture = sensor_data["soil_moisture"]
    temperature = sensor_data["temperature"]
    humidity = sensor_data["humidity"]

    # Very dry soil
    if soil_moisture < 30:

        return {
            "irrigation_required": True,
            "pump_command": "ON",
            "status": "Irrigation Required",
            "message": "Soil moisture is low. Irrigation is recommended.",
            "reason": "Soil moisture is below 30%."
        }

    # Moderate moisture
    elif soil_moisture <= 50:

        return {
            "irrigation_required": False,
            "pump_command": "OFF",
            "status": "Monitor",
            "message": "Soil moisture is moderate. Continue monitoring.",
            "reason": "Soil moisture is between 30% and 50%."
        }

    # Sufficient moisture
    else:

        return {
            "irrigation_required": False,
            "pump_command": "OFF",
            "status": "Irrigation Not Required",
            "message": "Soil moisture is sufficient.",
            "reason": "Soil moisture is above 50%."
        }