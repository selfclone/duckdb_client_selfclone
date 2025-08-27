from net import NetAdapter
from connectionString import ConnectionString

class DuckDbConnection:
    def __init__(self, path : str):
        self._Connected = False
        self._adapter = None
        self._cs = ConnectionString(path)

    def Open(self):
        self._Connected = False
        self._connect()

    def Close(self):
        self._close()

    def _connect(self):
        self._adapter = NetAdapter(self._cs.Ip, self._cs.Port, self._cs.DBName)
        self._Connected = True
        self._cid = self._adapter.Start()

    def _close(self):
        #send message to server
        self._adapter._cid
        self._Connected = False

    def CheckConnected(self):
        if self._Connected == False:
            raise ValueError('Connection is not opened') from None

        