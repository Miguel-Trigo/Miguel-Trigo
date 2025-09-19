from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Database:
    client: AsyncIOMotorClient = None
    
    def __init__(self):
        self.mongo_url = os.environ['MONGO_URL']
        self.db_name = os.environ['DB_NAME']
    
    async def connect_to_mongo(self):
        """Create database connection"""
        self.client = AsyncIOMotorClient(self.mongo_url)
        self.db = self.client[self.db_name]
        
    async def close_mongo_connection(self):
        """Close database connection"""
        if self.client:
            self.client.close()
    
    async def get_collection(self, collection_name: str):
        """Get a specific collection"""
        return self.db[collection_name]

# Global database instance
database = Database()

async def get_database():
    """Dependency to get database instance"""
    return database