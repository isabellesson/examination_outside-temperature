# Importerar Enum för att skapa förutbestämda värden.
from enum import Enum

# Klassen ärver "Enum" och används för att definiera olika HTTP-koder. 
class ResultStatusHttp(Enum):
    OK = 200
    CREATED = 201
    INVALID = 400
    NOT_FOUND = 404
    ALREADY_EXISTS = 409
    FAILED = 500
    