from app.strategies.phone_strategy import PhoneStrategy
from app.schemas import ApplicationRequest

def test_phone_approved():
    strategy = PhoneStrategy()

    result = strategy.evaluate(
        ApplicationRequest(
            amount=2000000,
            monthly_income=3000000,
            employment_months=24,
            external_score=750,
            product="PHONE"
        )
    )
    assert result["approved"] is True
    

def test_phone_rejected():
    result = PhoneStrategy().evaluate(
        ApplicationRequest(
            amount=10000000,
            monthly_income=1000000,
            employment_months=3,
            external_score=500,
            product="PHONE"
        )
    )

    assert result["approved"] is False