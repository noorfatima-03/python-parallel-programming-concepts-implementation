from celery_tasks import generate_emergency_report


if __name__ == "__main__":
    result = generate_emergency_report.delay(
        "Harbor District",
        90,
        85
    )

    print("[Emergency Control Centre] Report task submitted.")
    print("Task ID:", result.id)
    print("Waiting for the worker to complete the report...")

    print("Result:", result.get(timeout=60))
