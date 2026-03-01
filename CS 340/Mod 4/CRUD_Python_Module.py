# Import MongoDB client library
from pymongo import MongoClient

# Import ObjectId (not required yet, but useful for future update/delete)
from bson.objectid import ObjectId


class AnimalShelter(object):
    #CRUD operations for the Animal collection in MongoDB.
    #This class provides methods to Create and Read documents
    #from the 'animals' collection in the 'aac' database.

    def __init__(self):
        #Initialize the MongoDB connection.
        #This method runs automatically when an object of this class is created.

        # MongoDB authentication and connection details
        USER = 'aacuser'
        PASS = 'SNHU1234'   
        HOST = 'localhost'
        PORT = 27017
        DB = 'AAC'
        COL = 'animals'

        # Create a MongoDB client connection
        self.client = MongoClient(
                "mongodb://%s:%s@%s:%d/%s?authSource=admin" % (USER, PASS, HOST, PORT, DB)
            )

        # Access the database
        self.database = self.client[DB]

        # Access the collection
        self.collection = self.database[COL]

    def create(self, data):
        #Create (Insert) a new document into the animals collection.

        #param data: Dictionary containing key/value pairs for the document
        #return: True if the insert was successful, otherwise False

        try:
            # Validate that data exists and is a dictionary
            if data is None or not isinstance(data, dict):
                return False

            # Insert the document into MongoDB
            result = self.collection.insert_one(data)

            # Return True if MongoDB acknowledged the insert
            return result.acknowledged

        except Exception as e:
            print("CREATE ERROR:", e)  
            return False


    def read(self, query):
        #Read (Query) documents from the animals collection.

        #param query: Dictionary containing search criteria
        #return: List of matching documents, or an empty list if none found

        try:
            # Validate that the query exists and is a dictionary
            if query is None or not isinstance(query, dict):
                return []

            # Use find() to retrieve matching documents
            cursor = self.collection.find(query)

            # Convert the cursor to a list and return it
            return list(cursor)

        except Exception as e:
            print("READ ERROR:", e)  
            return []
