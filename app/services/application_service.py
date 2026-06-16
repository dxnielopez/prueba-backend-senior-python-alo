from app.strategies.factory import StrategyFactory

class ApplicationService:
    def __init__(
        self,
        repository
    ):
        self.repository = repository

    def create(
        self,
        db,
        request
    ):
        strategy = (
            StrategyFactory
            .get_strategy(
                request.product
            )
        )

        result = strategy.evaluate(
            request
        )

        return self.repository.create(
            db,
            request,
            result
        )

    def get(
        self,
        db,
        application_id
    ):
        return self.repository.get_by_id(
            db,
            application_id
        )

    def list(
        self,
        db,
        product
    ):
        return self.repository.list(
            db,
            product
        )