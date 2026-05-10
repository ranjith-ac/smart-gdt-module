import datetime

class Logger:
    @staticmethod
    def log(message):
        print(f"[{datetime.datetime.now()}] {message}")
