# Automated ML Model Retraining Service

Python • FastAPI • Celery • RabbitMQ • scikit-learn

This service monitors model accuracy, triggers retraining when it drops
below a threshold, and updates the deployed model automatically.

## Run

1) Start RabbitMQ  
   docker run -d --hostname rabbitmq --name rabbitmq -p 5672:5672 rabbitmq

2) Install deps  
   pip install -r requirements.txt

3) Start worker + scheduler  
   celery -A celery_app.celery_app worker --beat --loglevel=info

4) Start API  
   uvicorn app:app --reload

--

### Local testing without RabbitMQ (quick)

You can test the API and have tasks run synchronously without RabbitMQ by setting the `CELERY_TASK_ALWAYS_EAGER` environment variable to `1`.

PowerShell example:

```powershell
$env:CELERY_TASK_ALWAYS_EAGER='1'; .\.venv\Scripts\Activate.ps1; python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Or run the convenience script (does the above and starts the server in background):

```powershell
.\scripts\run_local.ps1
```

Then call the endpoints (e.g., POST `/trigger-retrain`) — tasks will execute immediately in the same process.

### Full stack with Docker Compose

1. Start services (RabbitMQ, API, worker):

```powershell
docker-compose up --build
```

2. The API will be available at http://127.0.0.1:8000/ and RabbitMQ management UI at http://127.0.0.1:15672/ (guest/guest).

### Environment variables

See `.env.example` for the environment variables used by this project:

- `BROKER_URL` - AMQP url for RabbitMQ (default: `amqp://guest:guest@localhost:5672//`)
- `CELERY_BACKEND` - backend for Celery (default: `rpc://`)
- `CELERY_TASK_ALWAYS_EAGER` - set to `1` to run tasks synchronously for local testing

