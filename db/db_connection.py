import configparser
import pymysql
from pymysql.err import MySQLError


class DBConnection:
    'establish a singleton connecton db'
    """this class will create only one instance"""
    __instance = None #to store the singleton instance
    
    def __new__(cls):
        """overide to implement singleton
        ensures only one instance of DBConnection is ever
        created"""
        
        if cls.__instance is None: # if no instance is created
            cls.__instance=super(DBConnection, cls).__new__(cls)
            cls.__instance.__initialize()#initialize the connection once
        return cls.__instance #return the same instance    
      
    def __initialize(self):
        """initialize the database connection using properties
        from the db_config.ini"""
        
        try:
            #load the configraton file
            config = configparser.ConfigParser()#import this lib # here we creaated obj config
            
            config.read("db_config.ini")
            #establish the Mysql connection
            self.connection = pymysql.connect(
                host = config.get("mysql","host"),
                user = config.get("mysql","user"),
                password = config.get("mysql","password"),
                database = config.get("mysql","database")
                
            )
            
            print("connected to Mysql database..")
                
        except MySQLError as e:
            print(f"Error while connecting to to MYSQL: {e}")
            self.connection =None
    
    def get_connection(self):
        return self.connection
    
    
    
    
    