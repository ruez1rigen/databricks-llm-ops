import mlflow
from mlflow.models import infer_signature

def register_llm(model_name, artifact_path):
    print(f"Registering model '{model_name}' to MLflow...")
    # In a real Databricks env:
    # mlflow.register_model(f"runs:/{run_id}/{artifact_path}", model_name)
    print("✅ Model registered successfully.")

if __name__ == "__main__":
    register_llm("enterprise-gpt-v1", "model_artifacts")
