class LoginError(Exception):
    def __str__(self):
        return "login failed"


class RoleError(Exception):
    def __str__(self):
        return "role error"


class NotFoundError(Exception):
    def __str__(self):
        return "not found error"


class TokenError(Exception):
    def __str__(self):
        return "token error"


class TokenKeyError(Exception):
    def __str__(self):
        return "there is no jwt key"


class RedisError(Exception):
    def __str__(self):
        return ""


class ValidationError(Exception):
    def __init__(self, message, path):
        self.path = path
        self.message = message

    def __str__(self):
        return self.message
