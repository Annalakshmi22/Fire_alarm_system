def log_event(message):
    with open("fire_log.txt", "a") as file:
        file.write(message + "\n")