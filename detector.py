from config import TEMPERATURE_THRESHOLD, SMOKE_THRESHOLD

def detect_fire(temp, smoke):
    if temp > TEMPERATURE_THRESHOLD and smoke > SMOKE_THRESHOLD:
        return True
    return False