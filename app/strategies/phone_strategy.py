from .base import EvaluationStrategy

class PhoneStrategy(EvaluationStrategy):

    def evaluate(self, application):
        reasons = []

        installment = (
            application.amount / 12
        )

        if application.external_score < 700:
            reasons.append(
                "Score menor a 700"
            )

        if application.employment_months < 12:
            reasons.append(
                "Antigüedad laboral menor a 12 meses"
            )

        if installment > (
            application.monthly_income * 0.25
        ):
            reasons.append(
                "Cuota supera 25% del ingreso"
            )

        return {
            "approved": len(reasons) == 0,
            "reasons": reasons
        }