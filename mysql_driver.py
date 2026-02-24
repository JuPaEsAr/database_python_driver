from dataclasses import dataclass, field
import mysql.connector
from typing import Union 

@dataclass
class MySQLDriver:
    '''A MySQL driver class to manage database connections and operations.'''
    host: str = field(init=True)
    user: str = field(init=True)
    password: str = field(init=True)
    database: str = field(init=True, default="")
    connection: Union[mysql.connector.connection.MySQLConnection, None] = field(init=False, default=None)

    def __post_init__(self) -> Union[mysql.connector.connection.MySQLConnection, None]:
        '''Initialize the MySQL connection after the dataclass is created.'''
        if self.database == "":
            config_connection = {
                'host': self.host,
                'user': self.user,
                'password': self.password,
                'raise_on_warnings': True
            }
        else:            
            config_connection = {
                'host': self.host,
                'user': self.user,
                'password': self.password,
                'database': self.database,
                'raise_on_warnings': True
            }

        try:
            self.connection = mysql.connector.connect(**config_connection)
            return self.connection
        except mysql.connector.Error as e:
            print(f"Error connecting to MySQL: {e}")
            return None

    def create_database(self, database_name: str) -> bool:
        '''Create a new database with the given name.'''
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"CREATE DATABASE {database_name}")
            return True
        except mysql.connector.Error as e:
            print(f"Error creating database: {e}")
            return False
        finally:
            if cursor:
                cursor.close()

    def show_databases(self) -> list:
        '''Show all databases in the MySQL server.'''
        try:
            cursor = self.connection.cursor()
            cursor.execute("SHOW DATABASES")
            databases = cursor.fetchall()
            return [db for db in databases]
        except mysql.connector.Error as e:
            print(f"Error showing databases: {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def create_table(self, table_name: str, columns: str) -> bool:
        '''Create a new table with the given name and columns.'''
        if self.database == "":
            print("No database selected. Please select a database before creating a table.")
            return False
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"CREATE TABLE {table_name} ({columns})")
            return True
        except mysql.connector.Error as e:
            print(f"Error creating table: {e}")
            return False
        finally:
            if cursor:
                cursor.close()

    def show_tables(self) -> list:
        '''Show all tables in the selected database.'''
        if self.database == "":
            print("No database selected. Please select a database before showing tables.")
            return []
        try:
            cursor = self.connection.cursor()
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            return [table for table in tables]
        except mysql.connector.Error as e:
            print(f"Error showing tables: {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def add_primary_key_to_table(self, table_name: str, column_name: str) -> bool:
        '''Add a primary key to the specified column in the given table.'''
        if self.database == "":
            print("No database selected. Please select a database before adding a primary key.")
            return False
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"ALTER TABLE {table_name} ADD PRIMARY KEY ({column_name})")
            return True
        except mysql.connector.Error as e:
            print(f"Error adding primary key: {e}")
            return False
        finally:
            if cursor:
                cursor.close()
    
    def insert_data_into_table(self, table_name: str, columns: str, values: str) -> bool:
        '''Insert a single record into the specified table with the given columns and values.'''
        if self.database == "":
            print("No database selected. Please select a database before inserting data.")
            return False
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"INSERT INTO {table_name} ({columns}) VALUES ({values})")
            self.connection.commit()
            print(cursor.rowcount, "One record inserted.")
            return True
        except mysql.connector.Error as e:
            print(f"Error inserting data: {e}")
            return False
        finally:
            if cursor:
                cursor.close()

    def insert_many_data_into_table(self, table_name: str, columns: str, doc_type: str, values: list[tuple]) -> bool:
        '''Insert multiple records into the specified table with the given columns and values.'''
        if self.database == "":
            print("No database selected. Please select a database before inserting data.")
            return False
        try:
            cursor = self.connection.cursor()
            cursor.executemany(f"INSERT INTO {table_name} ({columns}) VALUES ({doc_type})", values)
            self.connection.commit()
            print(cursor.rowcount, "Records inserted.")
            return True
        except mysql.connector.Error as e:
            print(f"Error inserting data: {e}")
            return False
        finally:
            if cursor:
                cursor.close()

    def select_all_data_from_table(self, table_name: str) -> list:
        '''Select all records from the specified table.'''
        if self.database == "":
            print("No database selected. Please select a database before selecting data.")
            return []
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"SELECT * FROM {table_name}")
            data = cursor.fetchall()
            return [row for row in data]
        except mysql.connector.Error as e:
            print(f"Error selecting data: {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def select_columns_data_from_table(self, table_name: str, columns: str) -> list:
        '''Select specific columns from the specified table.'''
        if self.database == "":
            print("No database selected. Please select a database before selecting data.")
            return []
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"SELECT {columns} FROM {table_name}")
            data = cursor.fetchall()
            return [row for row in data]
        except mysql.connector.Error as e:
            print(f"Error selecting data: {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def select_one_record_from_table(self, table_name: str) -> Union[tuple, None]:
        '''Select a single record from the specified table.'''
        if self.database == "":
            print("No database selected. Please select a database before selecting data.")
            return None
        try:
            cursor = self.connection.cursor(buffered=True)
            cursor.execute(f"SELECT * FROM {table_name}")
            data = cursor.fetchone()
            return data
        except mysql.connector.Error as e:
            print(f"Error selecting data: {e}")
            return None
        finally:
            if cursor:
                cursor.close()

    def filter_data_from_table(self, table_name: str, condition: str) -> list:
        '''Filter records from the specified table based on the given condition.'''
        if self.database == "":
            print("No database selected. Please select a database before filtering data.")
            return []
        try:
            cursor = self.connection.cursor(buffered=True)
            cursor.execute(f"SELECT * FROM {table_name} WHERE {condition}")
            data = cursor.fetchall()
            return [row for row in data]
        except mysql.connector.Error as e:
            print(f"Error filtering data: {e}")
            return []
        finally:
           if cursor:
               cursor.close()

    def sort_data_from_table(self, table_name: str, column_name: str, order: str = "ASC") -> list:
        '''Sort records from the specified table based on the given column and order (ASC or DESC).'''
        if self.database == "":
            print("No database selected. Please select a database before sorting data.")
            return []
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"SELECT * FROM {table_name} ORDER BY {column_name} {order}")
            data = cursor.fetchall()
            return [row for row in data]
        except mysql.connector.Error as e:
            print(f"Error sorting data: {e}")
            return []
        finally:
            if cursor:
                cursor.close()

    def delete_data_from_table(self, table_name: str, condition: str) -> bool:
            '''Delete records from the specified table based on the given condition.'''
            if self.database == "":
                print("No database selected. Please select a database before deleting data.")
                return False
            try:
                cursor = self.connection.cursor()
                cursor.execute(f"DELETE FROM {table_name} WHERE {condition}")
                self.connection.commit()
                print(cursor.rowcount, "Records deleted.")
                return True
            except mysql.connector.Error as e:
                print(f"Error deleting data: {e}")
                return False
            finally:
                if cursor:
                    cursor.close()

    def drop_table(self, table_name: str) -> bool:
        '''Drop the specified table from the selected database.'''
        if self.database == "":
            print("No database selected. Please select a database before dropping a table.")
            return False
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"DROP TABLE IF EXISTS {table_name}")
            return True
        except mysql.connector.Error as e:
            print(f"Error dropping table: {e}")
            return False
        finally:
            if cursor:
                cursor.close()

    def update_data_in_table(self, table_name: str, set_values: str, condition: str) -> bool:
        '''Update records in the specified table based on the given set values and condition.'''
        if self.database == "":
            print("No database selected. Please select a database before updating data.")
            return False
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"UPDATE {table_name} SET {set_values} WHERE {condition}")
            self.connection.commit()
            print(cursor.rowcount, "Records updated.")
            return True
        except mysql.connector.Error as e:
            print(f"Error updating data: {e}")
            return False
        finally:
            if cursor:
                cursor.close()