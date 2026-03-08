import json
import math
import redis
import statistics
import paho.mqtt.client as mqtt
from paho.mqtt.client import CallbackAPIVersion

# --- CONFIGURATION ---
r = redis.Redis(host='localhost', port=6379, decode_responses=True)
history = {}  # Format: {"T101_Wind speed (m/s)": [values...]}

def is_redis_available():
    try:
        return r.ping()
    except:
        return False

def is_invalid(val):
    return val is None or (isinstance(val, float) and math.isnan(val)) or val == 0

def get_fallback(key):
    """Return median of history or a default if no history"""
    vals = history.get(key, [])
    if not vals:
        return 1.0 # Safe default
    return statistics.median(vals)

def update_history(key, val):
    if not is_invalid(val):
        history.setdefault(key, []).append(val)
        if len(history[key]) > 100:
            history[key].pop(0)

# --- MQTT CALLBACK ---
def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        tid = payload.get("turbine_id", "Unknown")
        data = payload.get("data", {})

        # Field Names
        W_KEY, P_KEY, E_KEY = "Wind speed (m/s)", "Power (kW)", "Energy Export (kWh)"
        
        # 1. Capture current values
        w, p, e = data.get(W_KEY), data.get(P_KEY), data.get(E_KEY)

        # 2. Add valid values to history
        update_history(f"{tid}_{W_KEY}", w)
        update_history(f"{tid}_{P_KEY}", p)
        update_history(f"{tid}_{E_KEY}", e)

        # 3. Smart Reconstruction Logic
        # Fix Wind
        if is_invalid(w):
            if not is_invalid(p): w = round(p / 90.0, 3)
            elif not is_invalid(e): w = round((e / 0.25) / 90.0, 3)
            else: w = get_fallback(f"{tid}_{W_KEY}")
            print(f"[REPAIRED] {tid} {W_KEY} reconstructed")

        # Fix Power
        if is_invalid(p):
            if not is_invalid(w): p = round(w * 90.0, 2)
            elif not is_invalid(e): p = round(e / 0.25, 2)
            else: p = get_fallback(f"{tid}_{P_KEY}")
            print(f"[REPAIRED] {tid} {P_KEY} reconstructed")

        # Fix Energy
        if is_invalid(e):
            if not is_invalid(p): e = round(p * 0.25, 2)
            elif not is_invalid(w): e = round((w * 90.0) * 0.25, 2)
            else: e = get_fallback(f"{tid}_{E_KEY}")
            print(f"[REPAIRED] {tid} {E_KEY} reconstructed")

        # 4. Update payload and send
        data.update({W_KEY: w, P_KEY: p, E_KEY: e})
        
        if is_redis_available():
            r.publish("wind_stream", json.dumps(payload))
            print(f"[SUCCESS] Sent Reconstructed Data: {tid}")
        else:
            print(f"[WARNING] Redis Offline: {tid}")

    except Exception as ex:
        print(f"[ERROR] Logic failure: {ex}")

# --- START ---
client = mqtt.Client(CallbackAPIVersion.VERSION2)
client.connect("localhost", 1883)
client.subscribe("wind/turbine/data/#")
client.on_message = on_message

print("MQTT → Redis Bridge started (Smart Reconstruction Mode)...")
client.loop_forever()