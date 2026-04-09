# ABB Robot Control from Node-RED Using MQTT

Sends commands from Node-RED over MQTT to a Python bridge that forwards them to an ABB robot interface.

## Contents
- `python/abb_mqtt_bridge.py`
- `nodered/flow.json`
- `docs/system_overview.md`

## Topics
- Command: `robot/abb/cmd`
- Response: `robot/abb/response`

## Run
```bash
python3 python/abb_mqtt_bridge.py
```

Update the broker IP, ABB robot IP, and port before running.
