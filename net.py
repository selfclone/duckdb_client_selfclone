import socket
import uuid
from commandType import CommandTypeEnum

class NetAdapter:
    def __init__(self, addr : str, port : int, dbName : str):
        self._sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._sock.connect((addr, port))
        self._cid = None
        self._dbName = dbName

    def Start(self):
        self._cid = self.Send(CommandTypeEnum.CONNECT, self._dbName)

    def Send(self, command : CommandTypeEnum, query : str, CMID = None):
        self._sock.send(self._make_command(command, query, str(CMID)).encode())
        if command.name == "CLOSE":
            return

        res = self._sock.recv(1000)
        return self._get_responce(res.decode())
        
    def _make_command(self, command : CommandTypeEnum, query : str, CMID = None):
        #{CID/command_enum/CMID/query}
        return "{"+str(self._cid)+"/"+command.name + "/"+str(CMID)+"/" + query +"}"
    
    def _get_responce(self, res : str):
        #{CID/command_enum/CMID/error/result}
        sp = res.replace("{","").replace("}","").split('/', maxsplit=4)
        if len(sp) == 5:
            respUUID = uuid.UUID(sp[0])

            if respUUID != self._cid and self._cid != None:
                return
            if sp[3] != "":
                return sp[3]

            ct = CommandTypeEnum.value_of(sp[1])

            if ct.name == "FETCH":
                #(1, 'word1', 1, None)
                row = eval(sp[4])
                return row
            elif ct.name == "FETCHALL":
                # [(1, 'word1', 1, None), (2, 'word2', 2, None), (3, 'word3', 3, None), (4, 'word1', 1, None), (5, 'word2', 2, None), (6, 'word3', 3, None)]
                rows = eval(sp[4])
                return rows
            elif ct.name == "DESCRIBE":
                #[('aggr', 'STRING', None, None, None, None, None), ('id', 'NUMBER', None, None, None, None, None), ('word', 'STRING', None, None, None, None, None), ('wtype', 'NUMBER', None, None, None, None, None), ('im', 'STRING', None, None, None, None, None)]
                rows = eval(sp[4])
                return rows
            elif ct.name == "NONQUERY":
                return None
            elif ct.name == "QUERY":
                return sp[2]
            elif ct.name == "CONNECT":
                return respUUID