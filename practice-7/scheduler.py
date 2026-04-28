import schedule
import time
from app import run_batch

def job():
    run_batch()

schedule.every(5).minutes.do(job)

print("planirovanie zapusheno")

while True:
    schedule.run_pending()
    time.sleep(1)