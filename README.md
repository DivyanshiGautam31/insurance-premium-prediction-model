# Insurance Premium Category Predictor

ML-powered API that predicts a user's insurance premium category (**Low / Medium / High**) based on lifestyle and demographic inputs. Built with **FastAPI** (backend), **Streamlit** (frontend), and **scikit-learn** (RandomForest model).

## 🧠 How it works

User inputs (age, weight, height, income, smoker status, city, occupation) are converted into engineered features:
- **BMI** — from height & weight
- **Age Group** — young / adult / middle aged / senior
- **Lifestyle Risk** — derived from smoker status + BMI
- **City Tier** — 1, 2, or 3 based on city

These features are passed to a trained `RandomForestClassifier` which returns the predicted category along with a confidence score and class probabilities.

## 🛠️ Tech Stack

- **Backend:** FastAPI, Pydantic
- **Frontend:** Streamlit
- **ML:** scikit-learn (RandomForest), pandas
- **DB (prediction logs):** SQLite (swappable for AWS RDS)

## 📁 Project Structure

```
insurance_premium/
├── app.py                  # FastAPI app & endpoints
├── frontend.py              # Streamlit UI
├── db_logger.py              # Prediction logging
├── config/
│   └── city_tier.py          # Tier-1/2 city lists
├── model/
│   ├── model.pkl              # Trained RandomForest pipeline
│   └── predict.py             # Inference logic
├── Schema/
│   ├── user_input.py          # Request validation (Pydantic)
│   └── prediction_response.py # Response validation (Pydantic)
├── tests/
│   └── test_app.py            # Pytest test cases
├── requirements.txt
├── Dockerfile
└── .env.example
```

## 🚀 Running locally

```bash
# 1. Create & activate venv
python -m venv myenv
myenv\Scripts\activate        # Windows
# source myenv/bin/activate   # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Copy env file and adjust if needed
copy .env.example .env

# 4. Start the backend (Terminal 1)
uvicorn app:app --reload

# 5. Start the frontend (Terminal 2)
streamlit run frontend.py
```

Backend runs at `http://127.0.0.1:8000` (docs at `/docs`), frontend at `http://localhost:8501`.

## 🐳 Running with Docker

```bash
docker build -t insurance-premium-api .
docker run -p 8000:8000 insurance-premium-api
```

## 📡 API Endpoints

| Method | Endpoint   | Description                          |
|--------|-----------|----------------------------------------|
| GET    | `/`       | Health/welcome message                 |
| GET    | `/health` | Model load status + version            |
| POST   | `/predict`| Predict premium category from user data|

### Example request — `POST /predict`
```json
{
  "age": 30,
  "weight": 65,
  "height": 1.7,
  "income_lpa": 12,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

### Example response
```json
{
  "predicted_category": "Low",
  "confidence": 0.78,
  "class_probabilities": {"High": 0.01, "Low": 0.78, "Medium": 0.21}
}
```

## ✅ Running tests

```bash
pytest tests/
```

## 📌 Notes

- Model is pinned to `scikit-learn==1.6.1` (the version it was trained with) — upgrading scikit-learn can break unpickling, so keep this version pinned in `requirements.txt`.
- Every prediction is logged to a local SQLite DB (`predictions.db`) via `db_logger.py`. Swap the connection logic there for AWS RDS in production.
