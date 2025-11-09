import schedule
import time
from datetime import datetime

def ku_function():
    now = datetime.now()
    hour = now.hour
    repetitions = hour % 12
    if repetitions == 0:
        repetitions = 12
    result = " ".join(["Ку"] * repetitions)
    time_str = now.strftime("%H:%M:%S")
    print(f"[{time_str}] {result}")

def main():
    schedule.every().hour.at(":00").do(ku_function)
    ku_function()

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main()