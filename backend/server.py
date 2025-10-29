from fastapi import FastAPI, APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone, timedelta
from passlib.context import CryptContext
import jwt
from enum import Enum

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Security
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()
SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "prasimax-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 days

# Create the main app
app = FastAPI()
api_router = APIRouter(prefix="/api")

# Enums
class UserRole(str, Enum):
    ADMIN = "admin"
    MANAGER = "manager"
    STAFF = "staff"
    WAREHOUSE = "warehouse"

class OrderStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PROCESSING = "processing"
    READY_TO_SHIP = "ready_to_ship"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
    RETURNED = "returned"

class PaymentStatus(str, Enum):
    UNPAID = "unpaid"
    PARTIAL = "partial"
    PAID = "paid"

class StockMovementType(str, Enum):
    IN = "in"
    OUT = "out"
    ADJUSTMENT = "adjustment"
    TRANSFER = "transfer"

class ProductStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"

# Models
class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: str
    name: str
    role: UserRole
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UserCreate(BaseModel):
    email: str
    password: str
    name: str
    role: UserRole = UserRole.STAFF

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    user: User

class Category(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None

class Product(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    sku: str
    name: str
    description: Optional[str] = None
    category_id: str
    category_name: Optional[str] = None
    price: float
    cost: Optional[float] = None
    stock: int
    min_stock: int = 10
    warehouse_location: Optional[str] = None
    images: List[str] = []
    status: ProductStatus = ProductStatus.ACTIVE
    dimensions: Optional[dict] = None
    weight: Optional[float] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ProductCreate(BaseModel):
    sku: str
    name: str
    description: Optional[str] = None
    category_id: str
    price: float
    cost: Optional[float] = None
    stock: int
    min_stock: int = 10
    warehouse_location: Optional[str] = None
    images: List[str] = []
    status: ProductStatus = ProductStatus.ACTIVE
    dimensions: Optional[dict] = None
    weight: Optional[float] = None

class ProductUpdate(BaseModel):
    sku: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    category_id: Optional[str] = None
    price: Optional[float] = None
    cost: Optional[float] = None
    stock: Optional[int] = None
    min_stock: Optional[int] = None
    warehouse_location: Optional[str] = None
    images: Optional[List[str]] = None
    status: Optional[ProductStatus] = None
    dimensions: Optional[dict] = None
    weight: Optional[float] = None

class OrderItem(BaseModel):
    product_id: str
    product_name: str
    product_image: Optional[str] = None
    sku: str
    quantity: int
    unit_price: float
    subtotal: float

class Order(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    order_number: str
    customer_name: str
    customer_email: Optional[str] = None
    customer_phone: str
    shipping_address: str
    billing_address: Optional[str] = None
    items: List[OrderItem]
    subtotal: float
    discount: float = 0
    tax: float = 0
    shipping_cost: float = 0
    total: float
    payment_method: str
    payment_status: PaymentStatus
    order_status: OrderStatus
    notes: Optional[str] = None
    tracking_number: Optional[str] = None
    courier: Optional[str] = None
    timeline: List[dict] = []
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class OrderCreate(BaseModel):
    customer_name: str
    customer_email: Optional[str] = None
    customer_phone: str
    shipping_address: str
    billing_address: Optional[str] = None
    items: List[OrderItem]
    subtotal: float
    discount: float = 0
    tax: float = 0
    shipping_cost: float = 0
    total: float
    payment_method: str
    payment_status: PaymentStatus = PaymentStatus.UNPAID
    notes: Optional[str] = None

class OrderStatusUpdate(BaseModel):
    order_status: OrderStatus
    notes: Optional[str] = None

class StockMovement(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    product_id: str
    product_name: str
    sku: str
    movement_type: StockMovementType
    quantity: int
    reason: Optional[str] = None
    reference: Optional[str] = None
    warehouse: Optional[str] = None
    user_id: str
    user_name: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StockAdjustment(BaseModel):
    product_id: str
    quantity: int
    reason: str
    warehouse: Optional[str] = None

class Warehouse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    address: str
    capacity: Optional[int] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class WarehouseCreate(BaseModel):
    name: str
    address: str
    capacity: Optional[int] = None

# Helper Functions
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid authentication")
        
        user_doc = await db.users.find_one({"id": user_id}, {"_id": 0})
        if user_doc is None:
            raise HTTPException(status_code=401, detail="User not found")
        
        if isinstance(user_doc.get('created_at'), str):
            user_doc['created_at'] = datetime.fromisoformat(user_doc['created_at'])
        
        return User(**user_doc)
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

# Auth Routes
@api_router.post("/auth/register", response_model=User)
async def register(user_create: UserCreate):
    existing = await db.users.find_one({"email": user_create.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user_dict = user_create.model_dump(exclude={"password"})
    user = User(**user_dict)
    
    doc = user.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['password'] = hash_password(user_create.password)
    
    await db.users.insert_one(doc)
    return user

@api_router.post("/auth/login", response_model=Token)
async def login(user_login: UserLogin):
    user_doc = await db.users.find_one({"email": user_login.email}, {"_id": 0})
    if not user_doc or not verify_password(user_login.password, user_doc.get("password", "")):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    if isinstance(user_doc.get('created_at'), str):
        user_doc['created_at'] = datetime.fromisoformat(user_doc['created_at'])
    
    user = User(**{k: v for k, v in user_doc.items() if k != 'password'})
    access_token = create_access_token({"sub": user.id})
    
    return Token(access_token=access_token, token_type="bearer", user=user)

@api_router.get("/auth/me", response_model=User)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user

# Category Routes
@api_router.post("/categories", response_model=Category)
async def create_category(category_create: CategoryCreate, current_user: User = Depends(get_current_user)):
    category = Category(**category_create.model_dump())
    doc = category.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.categories.insert_one(doc)
    return category

@api_router.get("/categories", response_model=List[Category])
async def get_categories(current_user: User = Depends(get_current_user)):
    categories = await db.categories.find({}, {"_id": 0}).to_list(1000)
    for cat in categories:
        if isinstance(cat.get('created_at'), str):
            cat['created_at'] = datetime.fromisoformat(cat['created_at'])
    return categories

# Product Routes
@api_router.post("/products", response_model=Product)
async def create_product(product_create: ProductCreate, current_user: User = Depends(get_current_user)):
    # Get category name
    category = await db.categories.find_one({"id": product_create.category_id}, {"_id": 0})
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    product_dict = product_create.model_dump()
    product_dict['category_name'] = category['name']
    product = Product(**product_dict)
    
    doc = product.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    
    await db.products.insert_one(doc)
    return product

@api_router.get("/products", response_model=List[Product])
async def get_products(
    status: Optional[str] = None,
    category_id: Optional[str] = None,
    search: Optional[str] = None,
    current_user: User = Depends(get_current_user)
):
    query = {}
    if status:
        query['status'] = status
    if category_id:
        query['category_id'] = category_id
    if search:
        query['$or'] = [
            {"name": {"$regex": search, "$options": "i"}},
            {"sku": {"$regex": search, "$options": "i"}}
        ]
    
    products = await db.products.find(query, {"_id": 0}).to_list(1000)
    for prod in products:
        if isinstance(prod.get('created_at'), str):
            prod['created_at'] = datetime.fromisoformat(prod['created_at'])
        if isinstance(prod.get('updated_at'), str):
            prod['updated_at'] = datetime.fromisoformat(prod['updated_at'])
    return products

@api_router.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: str, current_user: User = Depends(get_current_user)):
    product = await db.products.find_one({"id": product_id}, {"_id": 0})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if isinstance(product.get('created_at'), str):
        product['created_at'] = datetime.fromisoformat(product['created_at'])
    if isinstance(product.get('updated_at'), str):
        product['updated_at'] = datetime.fromisoformat(product['updated_at'])
    
    return Product(**product)

@api_router.put("/products/{product_id}", response_model=Product)
async def update_product(
    product_id: str,
    product_update: ProductUpdate,
    current_user: User = Depends(get_current_user)
):
    product = await db.products.find_one({"id": product_id}, {"_id": 0})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    update_data = {k: v for k, v in product_update.model_dump().items() if v is not None}
    
    if 'category_id' in update_data:
        category = await db.categories.find_one({"id": update_data['category_id']}, {"_id": 0})
        if category:
            update_data['category_name'] = category['name']
    
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    await db.products.update_one({"id": product_id}, {"$set": update_data})
    
    updated_product = await db.products.find_one({"id": product_id}, {"_id": 0})
    if isinstance(updated_product.get('created_at'), str):
        updated_product['created_at'] = datetime.fromisoformat(updated_product['created_at'])
    if isinstance(updated_product.get('updated_at'), str):
        updated_product['updated_at'] = datetime.fromisoformat(updated_product['updated_at'])
    
    return Product(**updated_product)

@api_router.delete("/products/{product_id}")
async def delete_product(product_id: str, current_user: User = Depends(get_current_user)):
    result = await db.products.delete_one({"id": product_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted successfully"}

# Order Routes
@api_router.post("/orders", response_model=Order)
async def create_order(order_create: OrderCreate, current_user: User = Depends(get_current_user)):
    # Generate order number
    order_count = await db.orders.count_documents({})
    order_number = f"ORD-{datetime.now().year}-{order_count + 1:05d}"
    
    order_dict = order_create.model_dump()
    order_dict['order_number'] = order_number
    order_dict['order_status'] = OrderStatus.PENDING
    order_dict['timeline'] = [{
        "status": OrderStatus.PENDING,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user": current_user.name,
        "notes": "Order created"
    }]
    
    order = Order(**order_dict)
    
    doc = order.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    
    await db.orders.insert_one(doc)
    
    # Update stock
    for item in order.items:
        await db.products.update_one(
            {"id": item.product_id},
            {"$inc": {"stock": -item.quantity}}
        )
        
        # Record stock movement
        movement = StockMovement(
            product_id=item.product_id,
            product_name=item.product_name,
            sku=item.sku,
            movement_type=StockMovementType.OUT,
            quantity=item.quantity,
            reference=order_number,
            user_id=current_user.id,
            user_name=current_user.name
        )
        movement_doc = movement.model_dump()
        movement_doc['created_at'] = movement_doc['created_at'].isoformat()
        await db.stock_movements.insert_one(movement_doc)
    
    return order

@api_router.get("/orders", response_model=List[Order])
async def get_orders(
    status: Optional[str] = None,
    payment_status: Optional[str] = None,
    search: Optional[str] = None,
    current_user: User = Depends(get_current_user)
):
    query = {}
    if status:
        query['order_status'] = status
    if payment_status:
        query['payment_status'] = payment_status
    if search:
        query['$or'] = [
            {"order_number": {"$regex": search, "$options": "i"}},
            {"customer_name": {"$regex": search, "$options": "i"}},
            {"customer_phone": {"$regex": search, "$options": "i"}}
        ]
    
    orders = await db.orders.find(query, {"_id": 0}).sort("created_at", -1).to_list(1000)
    for order in orders:
        if isinstance(order.get('created_at'), str):
            order['created_at'] = datetime.fromisoformat(order['created_at'])
        if isinstance(order.get('updated_at'), str):
            order['updated_at'] = datetime.fromisoformat(order['updated_at'])
    return orders

@api_router.get("/orders/{order_id}", response_model=Order)
async def get_order(order_id: str, current_user: User = Depends(get_current_user)):
    order = await db.orders.find_one({"id": order_id}, {"_id": 0})
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    if isinstance(order.get('created_at'), str):
        order['created_at'] = datetime.fromisoformat(order['created_at'])
    if isinstance(order.get('updated_at'), str):
        order['updated_at'] = datetime.fromisoformat(order['updated_at'])
    
    return Order(**order)

@api_router.patch("/orders/{order_id}/status", response_model=Order)
async def update_order_status(
    order_id: str,
    status_update: OrderStatusUpdate,
    current_user: User = Depends(get_current_user)
):
    order = await db.orders.find_one({"id": order_id}, {"_id": 0})
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    timeline_entry = {
        "status": status_update.order_status,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user": current_user.name,
        "notes": status_update.notes or f"Status updated to {status_update.order_status}"
    }
    
    await db.orders.update_one(
        {"id": order_id},
        {
            "$set": {
                "order_status": status_update.order_status,
                "updated_at": datetime.now(timezone.utc).isoformat()
            },
            "$push": {"timeline": timeline_entry}
        }
    )
    
    updated_order = await db.orders.find_one({"id": order_id}, {"_id": 0})
    if isinstance(updated_order.get('created_at'), str):
        updated_order['created_at'] = datetime.fromisoformat(updated_order['created_at'])
    if isinstance(updated_order.get('updated_at'), str):
        updated_order['updated_at'] = datetime.fromisoformat(updated_order['updated_at'])
    
    return Order(**updated_order)

@api_router.patch("/orders/{order_id}/tracking")
async def update_tracking(
    order_id: str,
    tracking_number: str,
    courier: str,
    current_user: User = Depends(get_current_user)
):
    order = await db.orders.find_one({"id": order_id}, {"_id": 0})
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    await db.orders.update_one(
        {"id": order_id},
        {
            "$set": {
                "tracking_number": tracking_number,
                "courier": courier,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"message": "Tracking updated successfully"}

# Stock Movement Routes
@api_router.post("/stock/adjust")
async def adjust_stock(
    adjustment: StockAdjustment,
    current_user: User = Depends(get_current_user)
):
    product = await db.products.find_one({"id": adjustment.product_id}, {"_id": 0})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    await db.products.update_one(
        {"id": adjustment.product_id},
        {"$inc": {"stock": adjustment.quantity}}
    )
    
    movement = StockMovement(
        product_id=adjustment.product_id,
        product_name=product['name'],
        sku=product['sku'],
        movement_type=StockMovementType.ADJUSTMENT,
        quantity=adjustment.quantity,
        reason=adjustment.reason,
        warehouse=adjustment.warehouse,
        user_id=current_user.id,
        user_name=current_user.name
    )
    
    movement_doc = movement.model_dump()
    movement_doc['created_at'] = movement_doc['created_at'].isoformat()
    await db.stock_movements.insert_one(movement_doc)
    
    return {"message": "Stock adjusted successfully"}

@api_router.get("/stock/movements", response_model=List[StockMovement])
async def get_stock_movements(
    product_id: Optional[str] = None,
    current_user: User = Depends(get_current_user)
):
    query = {}
    if product_id:
        query['product_id'] = product_id
    
    movements = await db.stock_movements.find(query, {"_id": 0}).sort("created_at", -1).to_list(1000)
    for mov in movements:
        if isinstance(mov.get('created_at'), str):
            mov['created_at'] = datetime.fromisoformat(mov['created_at'])
    return movements

# Warehouse Routes
@api_router.post("/warehouses", response_model=Warehouse)
async def create_warehouse(warehouse_create: WarehouseCreate, current_user: User = Depends(get_current_user)):
    warehouse = Warehouse(**warehouse_create.model_dump())
    doc = warehouse.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    await db.warehouses.insert_one(doc)
    return warehouse

@api_router.get("/warehouses", response_model=List[Warehouse])
async def get_warehouses(current_user: User = Depends(get_current_user)):
    warehouses = await db.warehouses.find({}, {"_id": 0}).to_list(1000)
    for wh in warehouses:
        if isinstance(wh.get('created_at'), str):
            wh['created_at'] = datetime.fromisoformat(wh['created_at'])
    return warehouses

# Dashboard/Statistics Routes
@api_router.get("/dashboard/stats")
async def get_dashboard_stats(current_user: User = Depends(get_current_user)):
    total_products = await db.products.count_documents({})
    low_stock = await db.products.count_documents({"$expr": {"$lte": ["$stock", "$min_stock"]}})
    out_of_stock = await db.products.count_documents({"stock": 0})
    
    total_orders = await db.orders.count_documents({})
    pending_orders = await db.orders.count_documents({"order_status": OrderStatus.PENDING})
    processing_orders = await db.orders.count_documents({"order_status": OrderStatus.PROCESSING})
    
    # Calculate total stock value
    products = await db.products.find({}, {"_id": 0, "price": 1, "stock": 1}).to_list(10000)
    total_stock_value = sum(p.get('price', 0) * p.get('stock', 0) for p in products)
    
    # Get recent orders for sales data
    thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
    recent_orders = await db.orders.find(
        {"created_at": {"$gte": thirty_days_ago.isoformat()}},
        {"_id": 0, "total": 1}
    ).to_list(10000)
    total_sales_30d = sum(o.get('total', 0) for o in recent_orders)
    
    return {
        "total_products": total_products,
        "low_stock_items": low_stock,
        "out_of_stock_items": out_of_stock,
        "total_stock_value": total_stock_value,
        "total_orders": total_orders,
        "pending_orders": pending_orders,
        "processing_orders": processing_orders,
        "total_sales_30d": total_sales_30d
    }

@api_router.get("/reports/sales")
async def get_sales_report(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    current_user: User = Depends(get_current_user)
):
    query = {}
    if start_date and end_date:
        query['created_at'] = {
            "$gte": start_date,
            "$lte": end_date
        }
    
    orders = await db.orders.find(query, {"_id": 0}).to_list(10000)
    
    total_sales = sum(o.get('total', 0) for o in orders)
    total_orders = len(orders)
    avg_order_value = total_sales / total_orders if total_orders > 0 else 0
    
    # Group by date
    daily_sales = {}
    for order in orders:
        date_str = order.get('created_at', '')[:10] if isinstance(order.get('created_at'), str) else str(order.get('created_at', ''))[:10]
        if date_str not in daily_sales:
            daily_sales[date_str] = 0
        daily_sales[date_str] += order.get('total', 0)
    
    return {
        "total_sales": total_sales,
        "total_orders": total_orders,
        "average_order_value": avg_order_value,
        "daily_sales": daily_sales
    }

# Include router
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()