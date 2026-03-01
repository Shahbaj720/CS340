from pymongo import MongoClient
from pymongo.errors import PyMongoError

class AnimalShelterCRUD:
    def __init__(self, username, password):
        # Connect using your working MongoDB auth (AAC database)
        self.client = MongoClient(
            f"mongodb://{username}:{password}@127.0.0.1:27017/AAC?authSource=AAC"
        )
        self.database = self.client["AAC"]
        self.collection = self.database["animals"]

    def create(self, data):
        """Insert one document. Return True if successful else False."""
        if not isinstance(data, dict) or not data:
            return False
        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError:
            return False

    def read(self, query):
        """Find documents (must use find) and return as a list."""
        if not isinstance(query, dict):
            return []
        try:
            return list(self.collection.find(query))
        except PyMongoError:
            return []

    def update(self, query, update_data):
        """
        Update document(s).
        update_data should be Mongo format like: {"$set": {"name": "New"}}
        Return number of modified documents.
        """
        if not isinstance(query, dict) or not isinstance(update_data, dict) or not update_data:
            return 0
        try:
            result = self.collection.update_many(query, update_data)
            return result.modified_count
        except PyMongoError:
            return 0

    def delete(self, query):
        """Delete document(s). Return number deleted."""
        if not isinstance(query, dict):
            return 0
        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError:
            return 0
