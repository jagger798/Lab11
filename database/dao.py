from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        if conn is None:
            return []

        cur=conn.cursor(dictionary = True)
        query = "SELECT * FROM stazione"
        risultato=[]
        try:
            cur.execute(query)
            for row in cur:
                risultato.append(Stazione(**row))
            return risultato
        finally:
            cur.close()
            conn.close()


    @staticmethod
    def get_tratte_fino_a(anno):
        conn = DBConnect.get_connection()
        if conn is None:
            return []

        cur=conn.cursor(dictionary = True)
        query = "SELECT * FROM tratta WHERE anno <= %s"
        risultato=[]
        try:
            cur.execute(query,(anno,))
            for row in cur:
                risultato.append(Tratta(**row))
            return risultato
        finally:
            cur.close()
            conn.close()













