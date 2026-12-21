# Importerar Enum för att skapa förutbestämda värden.
from enum import Enum

# Klassen ärver "Enum" och används för att definiera olika HTTP-koder. 
class ResultStatusHttp(Enum):
    Ok = 200
    Created = 201
    Invalid = 400
    Not_Found = 404
    Already_Exist = 409
    Failed = 500
    