from fastapi.exceptions import HTTPException


class DocumentNotFoundError(HTTPException):
    pass
