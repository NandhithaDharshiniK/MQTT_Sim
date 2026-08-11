import paho.mqtt.client as mqtt
import json
import random
import time
from datetime import datetime

# ==========================================
# MQTT BROKER DETAILS
# ==========================================

BROKER_IP = "172.17.1.88"
BROKER_PORT = 1883

# MQTT topic
TOPIC = "college/sensor/data"


# ==========================================
# CREATE MQTT CLIENT
# ==========================================

client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)


# ==========================================
# CONNECTION CALLBACK
# ==========================================

def on_connect(client, userdata, flags, reason_code, properties):

    if reason_code == 0:
        print("\n========================================")
        print("          MQTT PUBLISHER")
        print("========================================")
        print("Connected to MQTT Broker")
        print("Broker IP :", BROKER_IP)
        print("Port      :", BROKER_PORT)
        print("Topic     :", TOPIC)
        print("----------------------------------------")
        print("Generating sensor data...")
        print("----------------------------------------")

    else:
        print("Connection failed!")
        print("Reason code:", reason_code)


client.on_connect = on_connect


# ==========================================
# CONNECT TO BROKER
# ==========================================

try:

    client.connect(
        BROKER_IP,
        BROKER_PORT,
        60
    )

    # Start MQTT network communication
    client.loop_start()

    # Give the connection a moment to establish
    time.sleep(2)

    # ======================================
    # CONTINUOUS DATA GENERATION
    # ======================================

    while True:

        # Generate simulated sensor data
        temperature = round(random.uniform(25.0, 35.0), 2)

        humidity = round(random.uniform(45.0, 80.0), 2)

        pressure = round(random.uniform(1000.0, 1020.0), 2)

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        # Create data dictionary
        sensor_data = {
            "device_id": "ESP32_SIMULATED",
            "temperature": temperature,
            "humidity": humidity,
            "pressure": pressure,
            "timestamp": timestamp
        }

        # Convert dictionary into JSON
        message = json.dumps(sensor_data)

        # Publish message
        result = client.publish(
            TOPIC,
            message
        )

        # Check whether publishing was successful
        if result.rc == mqtt.MQTT_ERR_SUCCESS:

            print("\n========== DATA PUBLISHED =============")
            print("Device ID   :", sensor_data["device_id"])
            print("Temperature :", sensor_data["temperature"], "°C")
            print("Humidity    :", sensor_data["humidity"], "%")
            print("Pressure    :", sensor_data["pressure"], "hPa")
            print("Timestamp   :", sensor_data["timestamp"])
            print("========================================")

        else:

            print("Failed to publish data")

        # Wait 2 seconds before generating
        # the next data packet
        time.sleep(2)


except KeyboardInterrupt:

    print("\nPublisher stopped by user.")


except Exception as error:

    print("\nError:", error)


finally:

    client.loop_stop()
    client.disconnect()