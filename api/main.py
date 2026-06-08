from fastapi import FastAPI

app = FastAPI()

@app.get("/api/local-test")
def test_endpoint():
    # This mocks a clean dataset that an analyst would send
    return [
        {"Product": "Laptop", "Category": "Electronics", "Sales": 1200, "Date": "2026-06-01"},
        {"Product": "Smartphone", "Category": "Electronics", "Sales": 850, "Date": "2026-06-02"},
        {"Product": "Desk Chair", "Category": "Furniture", "Sales": 250, "Date": "2026-06-02"},
        {"Product": "Monitor", "Category": "Electronics", "Sales": 400, "Date": "2026-06-03"}
    ]