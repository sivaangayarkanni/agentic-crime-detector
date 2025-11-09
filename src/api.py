from fastapi import FastAPI
from crime_data_agent import CrimeDataAgent
from alerting_system import CrimeAlertingSystem

app = FastAPI(title="Crime Detection API")
agent = CrimeDataAgent()
alerting = CrimeAlertingSystem()

@app.get("/")
def root():
    return {"message": "Crime Detection API"}

@app.post("/query")
def query_crime_data(question: str):
    return agent.ask(question)

@app.get("/alerts")
def get_alerts(year: int = None):
    return alerting.check_alerts(year)

@app.post("/predict")
def predict_crime(area: str, year: int):
    # Add prediction logic
    return {"area": area, "year": year, "prediction": "high_risk"}