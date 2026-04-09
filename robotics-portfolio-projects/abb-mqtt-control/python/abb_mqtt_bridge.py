import json
import socket
import paho.mqtt.client as mqtt

MQTT_BROKER = "192.168.4.1"
MQTT_PORT = 1883
MQTT_TOPIC_CMD = "robot/abb/cmd"
MQTT_TOPIC_RESP = "robot/abb/response"

ABB_IP = "192.168.1.50"
ABB_PORT = 1025

def send_abb_command(command):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((ABB_IP, ABB_PORT))
            s.sendall((command + "\n").encode())
            response = s.recv(1024).decode().strip()
            return response if response else "No response"
    except Exception as exc:
        return f"ERROR: {exc}"

def on_connect(client, userdata, flags, rc):
    print(f"Connected to MQTT broker with result code {rc}")
    client.subscribe(MQTT_TOPIC_CMD)

def on_message(client, userdata, msg):
    command = msg.payload.decode().strip()
    if command == "wave":
        robot_command = "WAVE"
    elif command == "home":
        robot_command = "HOME"
    elif command == "stop":
        robot_command = "STOP"
    else:
        robot_command = command.upper()

    reply = send_abb_command(robot_command)
    payload = {
        "requested_command": command,
        "sent_to_robot": robot_command,
        "robot_reply": reply,
    }
    client.publish(MQTT_TOPIC_RESP, json.dumps(payload))

def main():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.loop_forever()

if __name__ == "__main__":
    main()
