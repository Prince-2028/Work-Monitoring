
import asyncio
import logging

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.triggers.cron import CronTrigger

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

scheduler = AsyncIOScheduler(timezone="Asia/Kolkata")


# Run every 10 minutes
async def hello_world_job():
    print("Hello World!", flush=True)


# Run every day at 10 AM
async def daily_monitoring_job():
    print("AI Work Monitoring Agent Started!", flush=True)

    # Google Sheets integration will be added here later.


async def main():

    scheduler.add_job(
        hello_world_job,
        trigger=IntervalTrigger(minutes=1),
        id="hello_world",
        replace_existing=True,
        max_instances=1
    )

    scheduler.add_job(
        daily_monitoring_job,
        trigger=CronTrigger(
            hour=10,
            minute=0
        ),
        id="daily_monitoring",
        replace_existing=True,
        max_instances=1
    )

    scheduler.start()

    print("Scheduler Started Successfully!", flush=True)
    print("Hello World: Every 10 Minutes", flush=True)
    print("AI Monitoring: Daily at 10 AM", flush=True)

    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main())
