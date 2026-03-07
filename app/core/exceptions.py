class AppException(Exception):
    pass


class NotFoundError(AppException):
    pass


class ValidationError(AppException):
    pass


class OrganizationNotFoundError(NotFoundError):
    pass


class BuildingNotFoundError(NotFoundError):
    pass


class ActivityNotFoundError(NotFoundError):
    pass


class MaxActivityLevelError(ValidationError):
    pass
