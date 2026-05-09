import time

from src.core.queue import BaseQueue, queue
from src.services.job_service import process_job
from src.services.trigger_service import create_trigger


def worker_loop(queue: BaseQueue):
    print("Worker Started...")
    while True:

        print("Polling queue...")
        job_id = queue.dequeue()

        if job_id is None:
            print("Job not found...")
            time.sleep(1)
            continue
        print(f"Received Job: {job_id}")

        process_job(job_id)



if __name__ == "__main__":
    create_trigger(
        template_id=1,
        sender_email="test@example.com",
        recipients=[
            'james@test.com',
            'charlie@test.com',
            'hokeypokey@test.com'
        ],
        queue = queue
    )

    worker_loop(queue)