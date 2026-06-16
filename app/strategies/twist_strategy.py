from .base import EvaluationStrategy


class TwistStrategy(EvaluationStrategy):

    def evaluate(self, application):
        reasons = []

        installment = (
            application.amount / 12
        )

        if application.external_score < 600:
            reasons.append(
                "Score menor a 600"
            )

        if installment > (
            application.monthly_income * 0.35
        ):
            reasons.append(
                "Cuota supera 35% del ingreso"
            )

        return {
            "approved": len(reasons) == 0,
            "reasons": reasons
        }