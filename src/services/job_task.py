from src.core.celery_app import celery_app
from src.services.job_service import process_job


@celery_app.task(name="process_job")
def process_job_task(job_id: int):
    process_job(job_id)