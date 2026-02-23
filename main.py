from mysql_driver import MySQLDriver

if __name__ == "__main__":
    mysql_connection = MySQLDriver(
        host="localhost",
        user="root",
        password="",       
        database=""
    )
    # Imprime la instancia del driver para verificar la conexión
    if mysql_connection.connection is None:
        print("Connection to MySQL unsuccessfully.")