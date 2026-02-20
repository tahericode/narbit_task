class BaseAppException(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)


class ValidationError(BaseAppException):
    pass


class AuthenticationError(BaseAppException):
    pass


class AuthorizationError(BaseAppException):
    pass


class NotFoundError(BaseAppException):
    pass


class ConflictError(BaseAppException):
    pass

