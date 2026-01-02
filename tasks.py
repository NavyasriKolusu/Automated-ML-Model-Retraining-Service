from celery_app import celery_app
from monitor import evaluate_model
from retrain import retrain_model

@celery_app.task(name="tasks.monitor_performance_task")
def monitor_performance_task():
    score, threshold, below = evaluate_model()
    print(f"Current accuracy = {score:.3f}")
    if below:
        print("Performance dropped — triggering retrain...")
        retrain_model_task.delay()
    return score

@celery_app.task(name="tasks.retrain_model_task")
def retrain_model_task():
    new_score = retrain_model()
    print(f"Retrained model accuracy = {new_score:.3f}")
    return new_score
