from turtle import update

import pymongo

if __name__ == "__main__":
    try: 
        client = pymongo.MongoClient("mongodb://localhost:27017/")
        db = client["users"]
        collection = db["profiles"]

        # Insert a document
        document = {"name": "Alice", "age": 30}
        collection.insert_one(document)

        # Insert multiple documents
        documents = [
            {"name": "Bob", "age": 25},
            {"name": "Charlie", "age": 35}
        ]
        collection.insert_many(documents)

        # Find a document
        result = collection.find_one({"name": "Alice"})
        print(result)

        # Find multiple documents        
        results = collection.find()
        for doc in results:
            print(doc)

        # Sort documents by age        
        sorted_results = collection.find().sort("age", pymongo.ASCENDING)
        for doc in sorted_results:
            print(doc)

        # Delete one document
        remove_document = collection.delete_one({"name": {"$regex": "/^A/"}})    
        print(f"Deleted {remove_document.deleted_count} document(s)")

        # Delete multiple documents
        remove_documents = collection.delete_many({"age": {"$gt": 30}})
        print(f"Deleted {remove_documents.deleted_count} document(s)")  

        # Delete all documents
        remove_all = collection.delete_many({})
        print(f"Deleted {remove_all.deleted_count} document(s)")

        # Update a document
        update_result = collection.update_one({"name": "Bob"}, {"$set": {"age": 28}})
        print(f"Matched {update_result.matched_count} document(s) and modified {update_result.modified_count} document(s)")

        # Limit results
        limited_results = collection.find().limit(2)
        for doc in limited_results:
            print(doc)

        # Drop the colection
        collection.drop()
    
    except pymongo.errors.PyMongoError as e:
        print(f"An error occurred: {e}")