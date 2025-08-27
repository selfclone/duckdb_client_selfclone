import duckdb
from duckdb import DuckDBPyConnection

def create_words(fp : str):
    con = duckdb.connect(fp)
    con.sql("CREATE SEQUENCE seq_wordsid START 1;")
    con.sql("CREATE TABLE words (id INTEGER primary key default nextval('seq_wordsid'), word varchar(255), wtype integer, im blob)");
    con.table("words").show()
    con.close()

def get_nouns(fp : str):
    con = duckdb.connect(fp)
 #   con.sql("insert into words(word, wtype) values ('word1',1)")
 #   con.sql("insert into words(word, wtype) values ('word2',2)")
 #   con.sql("insert into words(word, wtype) values ('word3',3)")
    try:
        dd = con.table("words2").describe()
        print(dd.description)
        return dd
    except BaseException as re:
        print("Errorsadfsdfg:" + re.args[0])

    #res = con.sql("SELECT id, word, wtype, im from words")
    #rr = res.fetchmany(1)
    #return res

#create_words("test.duckdb")
get_nouns("test.duckdb")

a = "[(1, 'word1', 1, None), (2, 'word2', 2, None), (3, 'word3', 3, None), (4, 'word1', 1, None), (5, 'word2', 2, None), (6, 'word3', 3, None)]"
tt = eval(a)

#print(tt[1])

#[(1, 'word1', 1, None), (2, 'word2', 2, None), (3, 'word3', 3, None), (4, 'word1', 1, None), (5, 'word2', 2, None), (6, 'word3', 3, None)]