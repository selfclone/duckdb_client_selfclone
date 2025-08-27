import socket
from connection import DuckDbConnection
from command import DuckDBCommand
from reader import DuckDBReader

def aaa():

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('localhost',1234))

    msg = 'hello from where'

    sock.send(msg.encode())

    answer = sock.recv(1000)
    print(answer.decode())

    sock.send(msg.encode())
    answer = sock.recv(1000)
    print(answer.decode())

    sock.send('close this socket'.encode())

    sock.close()


def bbb():
    c = DuckDbConnection("localhost:1234/test")
    c.Open()
    cmd = DuckDBCommand(c)
    reader = cmd.ExecuteReader("select * from words")
    print(reader.FetchAll())

bbb()