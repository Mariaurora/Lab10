from database.DB_connect import DBConnect
from model.banca import Banca
from model.collegamento import Collegamento
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_collegamenti() :
        """
        Restituisce tutte le escursioni
        :return: un dizionario di tutte le Escursioni
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary = True)
        query="""SELECT LEAST(b.id_filiale_origine, b.id_filiale_destinazione) as id_1 , GREATEST(b.id_filiale_origine, b.id_filiale_destinazione) as id_2, SUM(b.importo) as somma_totale , COUNT(*) as num_bonifici
          FROM bonifico b 
          GROUP BY  LEAST(b.id_filiale_origine, b.id_filiale_destinazione), GREATEST(b.id_filiale_origine, b.id_filiale_destinazione)"""
        try:
            cursor.execute(query)
            for row in cursor:
                collegamento=Collegamento(id_1=row['id_1'],
                                          id_2=row['id_2'],
                                          somma_totale=row['somma_totale'],
                                          num_bonifici=row['num_bonifici'])
                result.append(collegamento)
        except Exception as e:
            print(f"Errore durante la query get_collegamenti: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_banche():
        """
        Restituisce tutte le escursioni
        :return: un dizionario di tutte le Escursioni
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary = True)
        query = """SELECT id, codice, nome
                   FROM banca"""
        try:
            cursor.execute(query)
            for row in cursor:
                banca=Banca(**row)
                result.append(banca)
        except Exception as e:
            print(f"Errore durante la query get_escursioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_filiali():
        """
        Restituisce tutte le escursioni
        :return: un dizionario di tutte le Escursioni
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary = True)
        query = """SELECT  id ,codice , nome, citta ,provincia ,latitudine ,longitudine
                   FROM filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(**row)
                result.append(filiale)
        except Exception as e:
            print(f"Errore durante la query get_escursioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result










