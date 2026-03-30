import winsound

def trigger_alarm():
    print("🚨 FIRE ALARM TRIGGERED 🚨")
    print("Playing alarm sound...")

    # Beep sound (frequency, duration)
    for _ in range(5):
        winsound.Beep(2500, 500)  # loud alarm-like sound