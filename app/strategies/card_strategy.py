from .base import EvaluationStrategy

class CardStrategy(EvaluationStrategy):

    def evaluate(self, application):
        approved = (
            application.external_score >= 550
            or (
                application.external_score >= 500
                and application.monthly_income >= 3000000
            )
        )

        reasons = []

        if not approved:
            reasons.append(
                "No cumple política CARD"
            )

        return {
            "approved": len(reasons) == 0,
            "reasons": reasons
        }