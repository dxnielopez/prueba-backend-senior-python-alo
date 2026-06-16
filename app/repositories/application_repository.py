from app.models import CreditApplication

class ApplicationRepository:
    def create(
        self,
        db,
        application,
        result
    ):
        entity = CreditApplication(
            amount=application.amount,
            monthly_income=application.monthly_income,
            employment_months=application.employment_months,
            external_score=application.external_score,
            product=application.product,
            decision=(
                "APPROVED"
                if result["approved"]
                else "REJECTED"
            ),
            reasons="|".join(
                result["reasons"]
            )
        )

        db.add(entity)
        db.commit()
        db.refresh(entity)

        return entity

    def get_by_id(
        self,
        db,
        application_id
    ):
        return (
            db.query(CreditApplication).filter(CreditApplication.id == application_id).first()
        )

    def list(
        self,
        db,
        status=None,
        product=None
    ):
        query = db.query(CreditApplication)

        if status:
            query = query.filter(CreditApplication.decision == status)

        if product:
            query = query.filter(CreditApplication.product == product)

        return query.all()