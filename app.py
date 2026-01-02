from fastapi import FastAPI
from tasks import monitor_performance_task, retrain_model_task
from model_store import initialize_model

app = FastAPI(title="Automated ML Retraining Service")


@app.on_event("startup")
def startup_event():
    # Ensure a model file exists when the API starts so monitoring can run immediately
    initialize_model()

@app.get("/")
def health():
    return {"status": "running"}

@app.post("/trigger-monitor")
def trigger_monitoring():
    monitor_performance_task.delay()
    return {"message": "Monitoring job queued"}

@app.post("/trigger-retrain")
def trigger_retrain():
    retrain_model_task.delay()
    return {"message": "Retraining job queued"}
