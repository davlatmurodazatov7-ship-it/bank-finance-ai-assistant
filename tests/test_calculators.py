
def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_zero_interest_loan(client):
    response = client.post(
        "/api/loan/calculate",
        json={
            "principal": 1200000,
            "annual_rate": 0,
            "months": 12
        }
    )
    assert response.status_code == 200
    assert response.json()["monthly_payment"] == 100000


def test_deposit_calculation(client):
    response = client.post(
        "/api/deposit/calculate",
        json={
            "principal": 1000000,
            "annual_rate": 12,
            "months": 12,
            "compound": True
        }
    )
    assert response.status_code == 200
    assert response.json()["final_amount"] > 1000000
