import oracledb
import os


class Database:
    def __init__(self, autocommit=True):
        self.__connection = oracledb.connect(user=os.environ['DBUSER'], password=os.environ['DBPWD'],
                                             host="198.168.52.211", port=1521, service_name="pdbora19c.dawsoncollege.qc.ca")
        self.__connection.autocommit = autocommit

    def run_file(self, file_path):
        statement_parts = []
        with self.__connection.cursor() as cursor:
            with open(file_path, 'r') as f:
                for line in f:
                    statement_parts.append(line)
                    if line.strip('\n').strip('\n\r').strip().endswith(';'):
                        statement = "".join(
                            statement_parts).strip().rstrip(';')
                        if statement:
                            try:
                                cursor.execute(statement)
                            except Exception as e:
                                print(e)
                        statement_parts = []

"""     def add_address(self, address):
        '''Add an address to the DB for the given Address object'''
        query = 'INSERT INTO flask_addresses (name, street, city, province) VALUES (:name, :street, :city, :province)'
        try:
            with self.__connection.cursor() as cursor:
                cursor.execute(query, name=address.name, street=address.street,
                               city=address.city, province=address.province)
        except oracledb.IntegrityError as e:
            print(f'Error: {e}')
        self.__connection.commit()

    def get_address(self, name):
        '''Returns an Address object based on the provided name'''
        query = 'SELECT name, street, city, province FROM flask_addresses WHERE name = :name'
        address = None
        try:
            with self.__connection.cursor() as cursor:
                cursor.execute(query, name=name)
                row = cursor.fetchone()
                address = Address(row[0], row[1], row[2], row[3])
        except oracledb.Error as e:
            print(f'Error: {e}')
        return address

    def get_addresses(self):
        '''Returns all Address objects in a list'''
        addresses = []
        query = 'SELECT name, street, city, province FROM flask_addresses'
        try:
            with self.__connection.cursor() as cursor:
                results = cursor.execute(query)
                for row in results:
                    addresses.append(Address(row[0], row[1], row[2], row[3]))
        except oracledb.Error as e:
            print(f'Error: {e}')
        return addresses """

def close(self):
        '''Closes the connection'''
        if self.__connection is not None:
            self.__connection.close()
            self.__connection = None


if __name__ == '__main__':
    print('Provide file to initialize database')
    file_path = input()
    if os.path.exists(file_path):
        db = Database()
        db.run_file(file_path)
        db.close()
    else:
        print('Invalid Path')
