# databricks-llm-ops 🧱🤖

Production-grade MLOps for Large Language Models. This repository demonstrates how to integrate LLM development with the Databricks Lakehouse.

## 🛠 Features
- **MLflow Tracking**: Logging model parameters, prompt templates, and evaluation scores.
- **Model Serving**: Deploying LLMs as REST endpoints for enterprise applications.
- **Delta Lake Integration**: Using Delta Lake as a vector store for RAG applications.

## 🚀 Pipeline Overview
1. **Ingest**: Pulling unstructured data into Delta Tables.
2. **Embed**: Generating embeddings using GPU-enabled Databricks clusters.
3. **Register**: Managing model versions in the MLflow Model Registry.
4. **Serve**: Real-time inference via Databricks Model Serving.

---
*Inspired by my Databricks LLM Application through Production certification.*
