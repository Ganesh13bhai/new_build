import os
from pymongo import MongoClient
from pydantic_settings import BaseSettings
from pydantic import BaseModel, Field, ConfigDict, EmailStr
import os
from pymongo import MongoClient
from pydantic_settings import BaseSettings
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from bson import ObjectId
from pydantic_core import core_schema
from typing import List, Optional # Import List and Optional

# 1. Pydantic class to read the .env file
class Settings(BaseSettings):
    MONGO_DB_URL: str
    SECRET_KEY: str = "a_very_secret_key_that_you_should_change"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440 # 1 day
    class Config:
        env_file = ".env"

settings = Settings()

# 2. Database Connection
client = MongoClient(settings.MONGO_DB_URL)
db = client.bep_cattle_feed
product_collection = db["products"]
user_collection = db["users"]
# Note: cart_collection is no longer needed here as it's frontend-only

print("✅ Connected to MongoDB...")

# 3. --- Define Data Schemas (Models) ---

class PyObjectId(ObjectId):
    @classmethod
    def __get_pydantic_core_schema__(
        cls, source_type, handler
    ):
        return core_schema.json_or_python_schema(
            json_schema=core_schema.str_schema(),
            python_schema=core_schema.is_instance_schema(ObjectId),
            serialization=core_schema.plain_serializer_function_ser_schema(
                lambda v: str(v)
            ),
        )

# Model for data *coming IN*
class ProductBase(BaseModel):
    name: str
    description: str
    price: float # This is the RETAIL price
    wholesale_price: float 
    unit: str
    category: str
    stock: int
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Premium Dairy Feed",
                "description": "High-quality feed",
                "price": 850,
                "wholesale_price": 750,
                "unit": "/50kg",
                "category": "dairy",
                "stock": 100
            }
        }
    )

# Model for data *coming OUT*
class Product(ProductBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    seller_id: PyObjectId = Field(default_factory=PyObjectId)
    seller_name: str
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str}
    )

# --- USER MODELS ---
class User(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    username: str
    role: str
    full_name: str
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str}
    )

class UserIn(BaseModel):
    username: str
    password: str
    role: str
    full_name: str

# Model for the token response
class Token(BaseModel):
    access_token: str
    token_type: str
