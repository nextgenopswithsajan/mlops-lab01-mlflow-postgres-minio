import os
import mlflow

os.environ["MLFLOW_TRACKING_URI"] = "http://localhost:5000"
os.environ["MLFLOW_S3_ENDPOINT_URL"] = "http://localhost:9000"
os.environ["AWS_ACCESS_KEY_ID"] = "minioadmin"
os.environ["AWS_SECRET_ACCESS_KEY"] = "minioadmin_password"

mlflow.set_experiment("lab01-local-tracking")

with mlflow.start_run(run_name="smoke-test"):
    mlflow.log_param("model_type", "baseline")
    mlflow.log_param("learning_rate", 0.01)
    mlflow.log_metric("rmse", 0.12)

    with open("run_notes.txt", "w", encoding="utf-8") as f:
        f.write("Lab 01 artifact stored in local MinIO (S3).\n")

    mlflow.log_artifact("run_notes.txt")

print("SUCCESS: Metadata logged to Postgres, artifact uploaded to MinIO.")

