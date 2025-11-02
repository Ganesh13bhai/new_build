from fastapi import FastAPI, HTTPException, status, Query, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import List, Optional
from pydantic import BaseModel
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from bson import ObjectId

import bcrypt # For password hashing

# Import all models and collections from database.py
from database import (
    product_collection,
    user_collection,
    Product,
    ProductBase,
    User,
    UserIn,
    Token,
    settings,
    PyObjectId
)
    # TokenData has been removed to fix ImportError

## Cart models removed; cart logic is now frontend-only

# Import our large list of products from the new file
from seed_data import all_products

app = FastAPI()

# --- CORS Configuration ---
origins = ["http://localhost:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- AUTHENTICATION & JWT ---

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/login")

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt

def verify_password(plain_password, hashed_password):
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def get_password_hash(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def get_user_by_username(username: str):
    user = user_collection.find_one({"username": username})
    return user

async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        full_name: str = payload.get("full_name", "Unknown User")
        if username is None:
            raise credentials_exception
    # TokenData removed; use username and full_name directly
    except JWTError:
        raise credentials_exception
        
    user = get_user_by_username(username=username)
    if user is None:
        raise credentials_exception
    
    return User(**user, id=user['_id'])


# --- 1. Root Endpoint ---
@app.get("/")
def read_root():
    return {"status": "BEP Backend is running!", "database": "Connected"}


# --- 2. Product Endpoints ---

@app.post("/api/products", 
          response_model=Product, 
          status_code=status.HTTP_201_CREATED)
def create_product(
    product: ProductBase, 
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "seller":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only 'seller' accounts can create products."
        )
        
    new_product = product.model_dump()
    new_product["seller_id"] = PyObjectId(current_user.id)
    new_product["seller_name"] = current_user.full_name
    
    result = product_collection.insert_one(new_product)
    
    if not result.inserted_id:
        raise HTTPException(status_code=500, detail="Failed to create product")
        
    created_product = product_collection.find_one({"_id": result.inserted_id})
    return Product(**created_product)


@app.get("/api/products", response_model=List[Product])
def get_products(
    search: Optional[str] = None,
    category: Optional[List[str]] = Query(None),
    min_price: Optional[float] = None,
    max_price: Optional[float] = None
):
    """
    Get a list of all products (public endpoint).
    This function now converts the DB data into the Pydantic Product model
    to ensure the 'id' is a string before sending it to the frontend.
    """
    query = {}
    if search:
        query["$or"] = [
            {"name": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}}
        ]
    if category:
        query["category"] = {"$in": category}
    price_query = {}
    if min_price is not None: price_query["$gte"] = min_price
    if max_price is not None: price_query["$lte"] = max_price
    if price_query: query["price"] = price_query

    # This filters out old/broken products from earlier
    query["wholesale_price"] = {"$exists": True}

    products_cursor = product_collection.find(query)
    
    # --- THIS IS THE FIX for the 422 Error ---
    # We must convert the raw data from MongoDB into our Pydantic `Product` model.
    # This process correctly converts the `_id` (an ObjectId) into a `id` (a string)
    # before sending it to the frontend.
    try:
        products_list = [Product(**prod) for prod in products_cursor]
    except Exception as e:
        print(f"Error validating product data: {e}")
        raise HTTPException(status_code=500, detail="Error validating product data")
        
    return products_list


@app.get("/api/products/{product_id}", response_model=Product)
def get_product_by_id(product_id: str):
    """
    Get a single product by its ID.
    """
    try:
        oid = ObjectId(product_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid product_id format")
        
    product = product_collection.find_one({"_id": oid})
    
    if product:
        return Product(**product)
    
    raise HTTPException(status_code=404, detail="Product not found")


# --- 3. User & Auth Endpoints ---

@app.post("/api/register", 
          response_model=User, 
          status_code=status.HTTP_201_CREATED)
def register_user(user_in: UserIn):
    if user_in.role not in ["buyer", "seller"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role must be 'buyer' or 'seller'"
        )

    existing_user = get_user_by_username(user_in.username)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username (phone or email) already registered"
        )
        
    hashed_password = get_password_hash(user_in.password)
    
    new_user = {
        "username": user_in.username,
        "password": hashed_password,
        "role": user_in.role,
        "full_name": user_in.full_name
    }
    
    result = user_collection.insert_one(new_user)
    
    if not result.inserted_id:
        raise HTTPException(status_code=500, detail="Failed to register user")
        
    created_user = user_collection.find_one({"_id": result.inserted_id})
    return User(**created_user, id=created_user['_id'])


@app.post("/api/login", response_model=Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    username = form_data.username
    user = get_user_by_username(username)
    
    if not user or not verify_password(form_data.password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["username"], "full_name": user["full_name"]},
        expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}




# --- 5. Seeder Endpoint ---

@app.get("/api/seed-products")
def seed_products(current_user: User = Depends(get_current_user)):
    """
    Clear this user's products and add all products from seed_data.py.
    This is a PROTECTED endpoint.
    """
    
    seller_id = PyObjectId(current_user.id)
    seller_name = current_user.full_name

    product_collection.delete_many({"seller_id": seller_id})
    
    products_to_insert = []
    for product_data in all_products:
        new_prod = product_data.copy() 
        new_prod["seller_id"] = seller_id
        new_prod["seller_name"] = seller_name
        products_to_insert.append(new_prod)
    
    try:
        product_collection.insert_many(products_to_insert)
        return {"status": "success", "products_added": len(products_to_insert)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))