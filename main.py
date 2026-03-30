from detector import detect_fire
from alarm import trigger_alarm
from notifier import send_notification
from utils.logger import log_event

def main():
    print("🔥 Fire Alarm System Started 🔥")

    while True:
        try:
            temp = float(input("Enter Temperature: "))
            smoke = float(input("Enter Smoke Level: "))

            if detect_fire(temp, smoke):
                trigger_alarm()
                send_notification()
                log_event(f"FIRE DETECTED: Temp={temp}, Smoke={smoke}")
            else:
                print("✅ Safe Condition")
                log_event(f"SAFE: Temp={temp}, Smoke={smoke}")

        except ValueError:
            print("Invalid input. Try again.")

if __name__ == "__main__":
    main()