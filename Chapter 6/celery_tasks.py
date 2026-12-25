from celery import Celery

app = Celery(
    "emergency_tasks",
    broker="pyamqp://guest@localhost//",
    backend="rpc://"
)


@app.task
def generate_emergency_report(district, rainfall, water_level):
    score = int(rainfall * 0.4 + water_level * 0.6)

    if score >= 75:
        level = "CRITICAL"
    elif score >= 60:
        level = "HIGH"
    elif score >= 35:
        level = "MODERATE"
    else:
        level = "LOW"

    return (
        f"Emergency report for {district}: "
        f"Risk Score = {score}, Risk Level = {level}"
    )
