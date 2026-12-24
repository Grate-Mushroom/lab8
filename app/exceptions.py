class CustomExceptionA(Exception):
    """Конфликт данных."""

    def __init__(
        self,
        message: str = "Custom A error",
        status_code: int = 409,
    ) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class CustomExceptionB(Exception):
    """Ресурс не найден."""

    def __init__(
        self,
        message: str = "Custom B error",
        status_code: int = 404,
    ) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)
