#from command import DuckDBCommand
import uuid
from commandType import CommandTypeEnum

class DuckDBReader:

    def __init__(self, command, CMID : uuid.UUID):
        self._command = command
        self._cmid = CMID

    def Fetch(self):
        return self._command._conn._adapter.Send(CommandTypeEnum.FETCH, "", self._cmid)
    
    def FetchAll(self):
        return self._command._conn._adapter.Send(CommandTypeEnum.FETCHALL, "", self._cmid)
