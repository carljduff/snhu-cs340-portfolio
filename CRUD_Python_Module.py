# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = username
        PASS = password
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
    
    # Sorts the animals collection in descending order to find the highest rec_num
    # Adds 1 to that highest value to get the next record number
    # If no records exist, the record number starts with 1
    def get_record_number(self):
        result = self.database.animals.find_one(sort=[("rec_num", -1)])
        if result:
            return result["rec_num"] + 1
        else:
            return 1
        
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        try:
            # Checks to make sure data is a dict type and data isn't empty
            if isinstance(data, dict) and data: 
                # Adds the next record number as the value of the rec_num key
                data["rec_num"] = self.get_record_number()
                # insert_one returns an object with a property "acknowledged" that lets me know if the insertion was acknowledged
                # True: success or False: failed 
                result = self.database.animals.insert_one(data)  # data should be dictionary   
                return result.acknowledged
            else: 
                return False
            # Base exception check for mongo errors to catch exceptions and returns False
        except PyMongoError:
            return False

    # Create method to implement the R in CRUD.
    def read(self, data):
        try:
            # Checks to make sure data is a dict type
            if isinstance(data, dict):
                # Returns a list with the results
                return list(self.database.animals.find(data))
            # returns empty list if data isn't a dict
            else:
                return []
            # Base exception check for mongo errors to catch exceptions and returns empty list
        except PyMongoError:
            return []
        
    # Update method to implement the U in CRUD.
    def update(self, query, updates):
        try:
            # Checks to make sure both are dict types and they're not empty
            if isinstance(query, dict) and isinstance(updates, dict) and query and updates:
                # Updates the document it finds first that matches the query
                result = self.database.animals.update_one(query, {"$set": updates})
                # modified_count is a property of the object returned from update_one
                return result.modified_count
            else:
                # Returns 0 since no documents were modified
                return 0
        except PyMongoError:
            return 0
        
    # Delete method to implement the D in CRUD.
    
    def delete(self, query):
        try: 
            # Checks to make sure query is a dict and it's not empty
            if isinstance(query, dict) and query:
                # Deletes the document it finds first that matches the query
                result = self.database.animals.delete_one(query)
                # deleted_count is a property of the object returned from delete_one
                return result.deleted_count
            else:
                # Returns 0 since no documents were deleted
                return 0
        except PyMongoError:
            return 0