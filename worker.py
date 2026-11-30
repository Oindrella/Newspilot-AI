from apscheduler.schedulers.blocking import BlockingScheduler
from newspilot.config import POLL_INTERVAL_MINUTES
from newspilot.collector import collect_once
from newspilot.db import init_db

def job():
    result = collect_once(send_notifications=True)
    print(f"Check complete: {result['inserted']} new stories, {result['updates']} follow-up developments")
    for error in result["errors"]: print("Warning:",error)

if __name__ == "__main__":
    init_db()
    print(f"NewsPilot worker running; checking every {POLL_INTERVAL_MINUTES} minutes.")
    job()
    scheduler = BlockingScheduler()
    scheduler.add_job(job,"interval",minutes=POLL_INTERVAL_MINUTES,max_instances=1)
    try: scheduler.start()
    except (KeyboardInterrupt,SystemExit): print("Worker stopped.")
