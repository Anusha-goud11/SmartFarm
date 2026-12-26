def generate_alerts(sensor_data):
    """
    Generate simple alerts based on current farm conditions.
    """

    alerts = []

    soil_moisture = sensor_data.get("soil_moisture")
    temperature = sensor_data.get("temperature")
    humidity = sensor_data.get("humidity")
    ph = sensor_data.get("ph")

    # -------------------------------
    # Soil Moisture Alerts
    # -------------------------------

    if soil_moisture is not None:

        if soil_moisture < 30:
            alerts.append({
                "type": "danger",
                "title": "Low Soil Moisture",
                "message": "Soil moisture is very low. Irrigation is recommended."
            })

        elif soil_moisture <= 50:
            alerts.append({
                "type": "warning",
                "title": "Moderate Soil Moisture",
                "message": "Soil moisture is moderate. Continue monitoring."
            })

        else:
            alerts.append({
                "type": "success",
                "title": "Good Soil Moisture",
                "message": "Soil moisture is at a sufficient level."
            })

    # -------------------------------
    # Temperature Alerts
    # -------------------------------

    if temperature is not None:

        if temperature >= 40:
            alerts.append({
                "type": "danger",
                "title": "Very High Temperature",
                "message": "Temperature is very high. Monitor the crop carefully."
            })

        elif temperature >= 35:
            alerts.append({
                "type": "warning",
                "title": "High Temperature",
                "message": "Temperature is higher than normal."
            })

    # -------------------------------
    # Humidity Alerts
    # -------------------------------

    if humidity is not None:

        if humidity >= 90:
            alerts.append({
                "type": "warning",
                "title": "Very High Humidity",
                "message": "High humidity detected. Monitor for possible fungal problems."
            })

        elif humidity < 30:
            alerts.append({
                "type": "warning",
                "title": "Low Humidity",
                "message": "Humidity is low. Monitor crop water requirements."
            })

    # -------------------------------
    # Soil pH Alerts
    # -------------------------------

    if ph is not None:

        if ph < 5.5:
            alerts.append({
                "type": "warning",
                "title": "Acidic Soil",
                "message": "Soil pH is low. Consider checking soil conditions."
            })

        elif ph > 8.0:
            alerts.append({
                "type": "warning",
                "title": "Alkaline Soil",
                "message": "Soil pH is high. Consider checking soil conditions."
            })

    # -------------------------------
    # Overall Status
    # -------------------------------

    if not alerts:

        alerts.append({
            "type": "success",
            "title": "Farm Conditions Normal",
            "message": "No major alerts detected."
        })

    return alerts