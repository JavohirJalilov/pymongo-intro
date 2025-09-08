from pymongo import MongoClient
from typing import Optional
import os

class MongoDatabase:
    def __init__(self, db_name: str):
        self._client: Optional[MongoClient] = None
        self._db = None
        username = os.getenv("MONGO_INITDB_ROOT_USERNAME", "root")
        password = os.getenv("MONGO_INITDB_ROOT_PASSWORD", "example")
        self._uri = f"mongodb://{username}:{password}@localhost:27017/"
        self._db_name = db_name
        " mongodb://root:example@mongodb:27017/"
        # Connect immediately
        self.connect()

        # Collections
        self.pipeline_log = self._db["pipeline_log"]
        self.face_log = self._db["face_log"]
        self.restarts_log = self._db["restarts_log"]

    def connect(self):
        """Connect to MongoDB"""
        self._client = MongoClient(self._uri)
        self._db = self._client[self._db_name]

    def disconnect(self):
        """Close MongoDB connection"""
        if self._client:
            self._client.close()

    # Example methods
    def insert_pipeline_log(self, data: dict):
        return self.pipeline_log.insert_one(data)

    def insert_face_log(self, data: dict):
        return self.face_log.insert_one(data)

    def insert_restart_log(self, data: dict):
        return self.restarts_log.insert_one(data)

    def get_pipeline_logs(self, limit: int = 10):
        cursor = self.pipeline_log.find().sort("_id", -1).limit(limit)
        return list(cursor)

    def get_face_logs(self, limit: int = 10):
        cursor = self.face_log.find().sort("_id", -1).limit(limit)
        return list(cursor)
