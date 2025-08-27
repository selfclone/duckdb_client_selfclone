import re

class ConnectionString:

    def __init__(self, connection = None):
        self._ip = ""
        self._port = 0
        self._dbName = ""

        if connection is not None:
            res = self._parseCS(connection)
            if res == 0:
                raise ValueError('Connection must be like adress:port/dbname') from None
            

    def _parseCS(self, cs : str):
        res = re.findall(r"(^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}|\S*):(\d{1,10})/(\S*)$", cs, flags=re.I)
        if res is not None:
            self._ip = res[0][0]
            self._port = int(res[0][1])
            self._dbName = res[0][2]

    @property
    def Ip(self):
        return self._ip
    
    @Ip.setter
    def Ip(self, value : str):
        self._ip = value

    @property
    def Port(self):
        return self._port
    
    @Port.setter
    def Port(self, value : int):
        self._port = value

    @property
    def DBName(self):
        return self._dbName
    
    @DBName.setter
    def DBName(self, value : str):
        self._dbName = value