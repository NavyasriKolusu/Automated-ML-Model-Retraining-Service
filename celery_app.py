from celery import Celery
import os

# Broker can be overridden with the BROKER_URL env var for local Docker/host setups.
# Default to localhost so a RabbitMQ container started with `-p 5672:5672` is reachable.
broker_url = os.environ.get("BROKER_URL", "amqp://guest:guest@localhost:5672//")
backend_url = os.environ.get("CELERY_BACKEND", "rpc://")

celery_app = Celery(
    "ml_retrain_service",
    broker=broker_url,
    backend=backend_url
)

# Support eager task execution for local testing (no broker required)
eager = os.environ.get("CELERY_TASK_ALWAYS_EAGER", "0").lower() in ("1", "true", "yes")
celery_app.conf.task_always_eager = eager

celery_app.conf.beat_schedule = {
    "monitor-performance-every-5-mins": {
        "task": "tasks.monitor_performance_task",
        "schedule": 300.0,
    }
}

celery_app.conf.timezone = "UTC"
