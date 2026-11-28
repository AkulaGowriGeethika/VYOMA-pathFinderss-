from fastapi import FastAPI
from schemas import SensorData
from model import predict

app = FastAPI(title="Smart Navigation API")

buffer = []

@app.get("/")
def home():
    return {"status": "Smart Navigation Backend Running"}

@app.post("/sensor")
def sensor(data: SensorData):
    global buffer

    sample = [
        data.ax, data.ay, data.az,
        data.gx, data.gy, data.gz
    ]

    buffer.append(sample)

    if len(buffer) > 50:
        buffer.pop(0)

    result = {
        "latitude": data.latitude,
        "longitude": data.longitude,
        "speed": data.speed,
        "heading": data.heading,
        "mode": "gnss" if data.latitude is not None else "dead_reckoning"
    }

    if len(buffer) == 50:
        displacement = predict(buffer)
        result["predicted_displacement_m"] = displacement

    return result