from connection import DuckDbConnection
from reader import DuckDBReader
from commandType import CommandTypeEnum
import uuid

class DuckDBCommand:
    def __init__(self, connection : DuckDbConnection):
        self._conn = connection

    def ExecuteNonQuery(self, query : str):
        return self._conn._adapter.Send(CommandTypeEnum.NONQUERY, query)
    
    def ExecuteReader(self, query : str):
        commandID = uuid.uuid4()
        self._conn._adapter.Send(CommandTypeEnum.QUERY, query, commandID)
        return DuckDBReader(self, commandID)