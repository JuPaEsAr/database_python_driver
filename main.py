from mysql_driver import MySQLDriver

if __name__ == "__main__":
    # Create an instance of the MySQLDriver class with the appropriate connection parameters
    mysql_connection = MySQLDriver(
        host="localhost",
        user="root",
        password="",       
        database=""
    )
    # Check if the connection was successful
    if mysql_connection.connection is None:
        print("Connection to MySQL unsuccessfully.")

    # Show databases
    list_databases = mysql_connection.show_databases()
    print(list_databases)

    # create a new database
    create_database = mysql_connection.create_database("users")
    print(create_database)
    
    # Overwrite the MySQLDriver instance with the new database selected
    mysql_connection = MySQLDriver(
        host="localhost",
        user="root",
        password="",       
        database="users"
    )

    # Create a new table in the selected database
    create_table = mysql_connection.create_table("user_info", "id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), email VARCHAR(255)")
    print(create_table)

    # Create a new record in the table
    create_record = mysql_connection.insert_data_into_table("user_info", "name, email", "'John Doe', 'john.doe@example.com'")
    print(create_record)

    # Create multiple records in the table
    create_many_data = mysql_connection.insert_many_data_into_table("user_info", "name, email", "%s, %s", [('Jane Doe', 'jane.doe@example.com'), ('Bob Smith', 'bob.smith@example.com')])
    print(create_many_data)

    # Show tables in the selected database
    show_tables = mysql_connection.show_tables()
    print(show_tables)

    # Select all data from the table
    select_all_data = mysql_connection.select_all_data_from_table("user_info")
    print(select_all_data)

    # Select specific columns from the table
    select_columns = mysql_connection.select_columns_data_from_table("user_info", "name")
    print(select_columns)

    # Select one record from the table
    select_one_record = mysql_connection.select_one_record_from_table("user_info")
    print(select_one_record)

    # Filter data from the table based on a condition
    filter_data = mysql_connection.filter_data_from_table("user_info", "id = 3")
    print(filter_data)

    # Sort data from the table based on a column and order
    sort_data = mysql_connection.sort_data_from_table("user_info", "name", "ASC")
    print(sort_data)

    # Delete a record from the table based on a condition
    delete_record = mysql_connection.delete_data_from_table("user_info", "id = 1")
    print(delete_record)

    # Update a record in the table based on a condition
    update_record = mysql_connection.update_data_in_table("user_info", "email = 'updated@example.com'", "id = 2")
    print(update_record)

    # Delete the table from the database
    delete_table = mysql_connection.drop_table("user_info")
    print(delete_table)