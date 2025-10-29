import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from passlib.context import CryptContext
import os
from datetime import datetime, timezone
import uuid

# Load env
MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DB_NAME = os.environ.get('DB_NAME', 'test_database')

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def seed_data():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    print("🌱 Starting data seeding...")
    
    # Clear existing data
    await db.users.delete_many({})
    await db.categories.delete_many({})
    await db.products.delete_many({})
    await db.orders.delete_many({})
    await db.stock_movements.delete_many({})
    print("✓ Cleared existing data")
    
    # Create admin user
    admin_user = {
        "id": str(uuid.uuid4()),
        "email": "admin@prasimax.com",
        "password": pwd_context.hash("admin123"),
        "name": "Admin Prasimax",
        "role": "admin",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    await db.users.insert_one(admin_user)
    print("✓ Created admin user (admin@prasimax.com / admin123)")
    
    # Create categories
    categories = [
        {"id": str(uuid.uuid4()), "name": "Laptops & Computers", "description": "High-performance computing devices", "created_at": datetime.now(timezone.utc).isoformat()},
        {"id": str(uuid.uuid4()), "name": "Computer Accessories", "description": "Keyboards, mice, and other accessories", "created_at": datetime.now(timezone.utc).isoformat()},
        {"id": str(uuid.uuid4()), "name": "Mobile Devices", "description": "Smartphones and tablets", "created_at": datetime.now(timezone.utc).isoformat()},
        {"id": str(uuid.uuid4()), "name": "Wearables", "description": "Smartwatches and fitness trackers", "created_at": datetime.now(timezone.utc).isoformat()},
        {"id": str(uuid.uuid4()), "name": "Photography", "description": "Cameras and photography equipment", "created_at": datetime.now(timezone.utc).isoformat()},
        {"id": str(uuid.uuid4()), "name": "Audio Equipment", "description": "Headsets, speakers, and audio accessories", "created_at": datetime.now(timezone.utc).isoformat()},
    ]
    await db.categories.insert_many(categories)
    print(f"✓ Created {len(categories)} categories")
    
    # Product images from vision expert
    product_images = {
        "laptop": "https://images.unsplash.com/photo-1511385348-a52b4a160dc2?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwxfHxsYXB0b3AlMjBjb21wdXRlcnxlbnwwfHx8fDE3NjE3MTQzMzd8MA&ixlib=rb-4.1.0&q=85",
        "mouse": "https://images.unsplash.com/photo-1660491083562-d91a64d6ea9c?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzl8MHwxfHNlYXJjaHwxfHx3aXJlbGVzcyUyMG1vdXNlfGVufDB8fHx8MTc2MTcxNDM0MXww&ixlib=rb-4.1.0&q=85",
        "keyboard": "https://images.unsplash.com/photo-1602025882379-e01cf08baa51?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzV8MHwxfHNlYXJjaHwxfHxtZWNoYW5pY2FsJTIwa2V5Ym9hcmR8ZW58MHx8fHwxNzYxNzE0MzQ1fDA&ixlib=rb-4.1.0&q=85",
        "headset": "https://images.unsplash.com/photo-1677086813101-496781a0f327?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDN8MHwxfHNlYXJjaHwxfHxnYW1pbmclMjBoZWFkc2V0fGVufDB8fHx8MTc2MTcxNDM1MHww&ixlib=rb-4.1.0&q=85",
        "smartphone": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzh8MHwxfHNlYXJjaHwyfHxzbWFydHBob25lfGVufDB8fHx8MTc2MTcwMjgxMXww&ixlib=rb-4.1.0&q=85",
        "tablet": "https://images.unsplash.com/photo-1672239069328-dd1535c0d78a?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzB8MHwxfHNlYXJjaHwxfHx0YWJsZXQlMjBkZXZpY2V8ZW58MHx8fHwxNzYxNzE0MzU4fDA&ixlib=rb-4.1.0&q=85",
        "smartwatch": "https://images.unsplash.com/photo-1660844817855-3ecc7ef21f12?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzZ8MHwxfHNlYXJjaHwxfHxzbWFydHdhdGNofGVufDB8fHx8MTc2MTcxNDM2M3ww&ixlib=rb-4.1.0&q=85",
        "camera": "https://images.unsplash.com/photo-1602903835460-0de5c9fab926?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDJ8MHwxfHNlYXJjaHwxfHxjYW1lcmElMjBEU0xSfGVufDB8fHx8MTc2MTcxNDM2N3ww&ixlib=rb-4.1.0&q=85",
        "speaker": "https://images.unsplash.com/photo-1589256469067-ea99122bbdc4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzB8MHwxfHNlYXJjaHwxfHxibHVldG9vdGglMjBzcGVha2VyfGVufDB8fHx8MTc2MTcxNDM3NXww&ixlib=rb-4.1.0&q=85",
        "usb": "https://images.unsplash.com/photo-1639675960002-2f414c58ed79?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzl8MHwxfHNlYXJjaHwyfHxVU0IlMjBjYWJsZXxlbnwwfHx8fDE3NjE3MTQzNzl8MA&ixlib=rb-4.1.0&q=85",
    }
    
    # Create products
    products = [
        {
            "id": str(uuid.uuid4()),
            "sku": "LPT-ASU-001",
            "name": "ASUS ROG Gaming Laptop",
            "description": "High-performance gaming laptop with RTX 4070, 32GB RAM, and 1TB SSD",
            "category_id": categories[0]["id"],
            "category_name": categories[0]["name"],
            "price": 25000000,
            "cost": 20000000,
            "stock": 15,
            "min_stock": 5,
            "warehouse_location": "A-01-001",
            "images": [product_images["laptop"]],
            "status": "active",
            "weight": 2.5,
            "dimensions": {"length": 40, "width": 30, "height": 3},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "sku": "MOU-LOG-002",
            "name": "Logitech G502 Wireless Gaming Mouse",
            "description": "High-precision wireless gaming mouse with customizable buttons",
            "category_id": categories[1]["id"],
            "category_name": categories[1]["name"],
            "price": 1200000,
            "cost": 900000,
            "stock": 45,
            "min_stock": 10,
            "warehouse_location": "B-02-015",
            "images": [product_images["mouse"]],
            "status": "active",
            "weight": 0.2,
            "dimensions": {"length": 15, "width": 8, "height": 5},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "sku": "KEY-MEC-003",
            "name": "Mechanical Keyboard RGB Pro",
            "description": "Premium mechanical keyboard with customizable RGB lighting",
            "category_id": categories[1]["id"],
            "category_name": categories[1]["name"],
            "price": 1800000,
            "cost": 1400000,
            "stock": 32,
            "min_stock": 10,
            "warehouse_location": "B-02-020",
            "images": [product_images["keyboard"]],
            "status": "active",
            "weight": 1.2,
            "dimensions": {"length": 45, "width": 15, "height": 4},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "sku": "HDS-GAM-004",
            "name": "Gaming Headset Pro X",
            "description": "7.1 surround sound gaming headset with noise cancellation",
            "category_id": categories[5]["id"],
            "category_name": categories[5]["name"],
            "price": 1500000,
            "cost": 1100000,
            "stock": 8,
            "min_stock": 10,
            "warehouse_location": "C-03-005",
            "images": [product_images["headset"]],
            "status": "active",
            "weight": 0.3,
            "dimensions": {"length": 20, "width": 18, "height": 10},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "sku": "PHN-SAM-005",
            "name": "Samsung Galaxy S24 Ultra",
            "description": "Latest flagship smartphone with advanced camera system",
            "category_id": categories[2]["id"],
            "category_name": categories[2]["name"],
            "price": 18000000,
            "cost": 15000000,
            "stock": 22,
            "min_stock": 5,
            "warehouse_location": "D-01-010",
            "images": [product_images["smartphone"]],
            "status": "active",
            "weight": 0.25,
            "dimensions": {"length": 16, "width": 8, "height": 1},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "sku": "TAB-IPD-006",
            "name": "iPad Pro 12.9 M2",
            "description": "Powerful tablet with M2 chip for professional work",
            "category_id": categories[2]["id"],
            "category_name": categories[2]["name"],
            "price": 16000000,
            "cost": 13000000,
            "stock": 18,
            "min_stock": 5,
            "warehouse_location": "D-01-015",
            "images": [product_images["tablet"]],
            "status": "active",
            "weight": 0.68,
            "dimensions": {"length": 28, "width": 21, "height": 1},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "sku": "WTC-APL-007",
            "name": "Apple Watch Series 9",
            "description": "Advanced smartwatch with health monitoring features",
            "category_id": categories[3]["id"],
            "category_name": categories[3]["name"],
            "price": 7500000,
            "cost": 6000000,
            "stock": 25,
            "min_stock": 8,
            "warehouse_location": "E-02-001",
            "images": [product_images["smartwatch"]],
            "status": "active",
            "weight": 0.05,
            "dimensions": {"length": 5, "width": 4, "height": 1},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "sku": "CAM-SON-008",
            "name": "Sony Alpha A7 IV Camera",
            "description": "Professional mirrorless camera with 4K video",
            "category_id": categories[4]["id"],
            "category_name": categories[4]["name"],
            "price": 35000000,
            "cost": 30000000,
            "stock": 10,
            "min_stock": 3,
            "warehouse_location": "F-01-005",
            "images": [product_images["camera"]],
            "status": "active",
            "weight": 0.66,
            "dimensions": {"length": 13, "width": 10, "height": 8},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "sku": "SPK-JBL-009",
            "name": "JBL Charge 5 Bluetooth Speaker",
            "description": "Portable waterproof speaker with powerful bass",
            "category_id": categories[5]["id"],
            "category_name": categories[5]["name"],
            "price": 2500000,
            "cost": 1800000,
            "stock": 40,
            "min_stock": 15,
            "warehouse_location": "C-03-020",
            "images": [product_images["speaker"]],
            "status": "active",
            "weight": 0.96,
            "dimensions": {"length": 22, "width": 10, "height": 10},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "sku": "CBL-USB-010",
            "name": "USB-C Premium Cable 2m",
            "description": "High-speed USB-C cable with fast charging support",
            "category_id": categories[1]["id"],
            "category_name": categories[1]["name"],
            "price": 150000,
            "cost": 80000,
            "stock": 0,
            "min_stock": 20,
            "warehouse_location": "B-02-050",
            "images": [product_images["usb"]],
            "status": "active",
            "weight": 0.05,
            "dimensions": {"length": 5, "width": 3, "height": 2},
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
    ]
    
    await db.products.insert_many(products)
    print(f"✓ Created {len(products)} products")
    
    # Create sample orders
    sample_orders = [
        {
            "id": str(uuid.uuid4()),
            "order_number": "ORD-2024-00001",
            "customer_name": "Budi Santoso",
            "customer_email": "budi@email.com",
            "customer_phone": "081234567890",
            "shipping_address": "Jl. Sudirman No. 123, Jakarta Selatan",
            "billing_address": "Jl. Sudirman No. 123, Jakarta Selatan",
            "items": [
                {
                    "product_id": products[0]["id"],
                    "product_name": products[0]["name"],
                    "product_image": products[0]["images"][0],
                    "sku": products[0]["sku"],
                    "quantity": 1,
                    "unit_price": products[0]["price"],
                    "subtotal": products[0]["price"]
                }
            ],
            "subtotal": 25000000,
            "discount": 0,
            "tax": 2500000,
            "shipping_cost": 50000,
            "total": 27550000,
            "payment_method": "Bank Transfer",
            "payment_status": "paid",
            "order_status": "processing",
            "notes": "",
            "tracking_number": "",
            "courier": "",
            "timeline": [
                {
                    "status": "pending",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "user": "Admin Prasimax",
                    "notes": "Order created"
                },
                {
                    "status": "confirmed",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "user": "Admin Prasimax",
                    "notes": "Payment confirmed"
                },
                {
                    "status": "processing",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "user": "Admin Prasimax",
                    "notes": "Order is being processed"
                }
            ],
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "order_number": "ORD-2024-00002",
            "customer_name": "Siti Nurhaliza",
            "customer_email": "siti@email.com",
            "customer_phone": "082345678901",
            "shipping_address": "Jl. Gatot Subroto No. 45, Bandung",
            "billing_address": "Jl. Gatot Subroto No. 45, Bandung",
            "items": [
                {
                    "product_id": products[4]["id"],
                    "product_name": products[4]["name"],
                    "product_image": products[4]["images"][0],
                    "sku": products[4]["sku"],
                    "quantity": 1,
                    "unit_price": products[4]["price"],
                    "subtotal": products[4]["price"]
                },
                {
                    "product_id": products[6]["id"],
                    "product_name": products[6]["name"],
                    "product_image": products[6]["images"][0],
                    "sku": products[6]["sku"],
                    "quantity": 1,
                    "unit_price": products[6]["price"],
                    "subtotal": products[6]["price"]
                }
            ],
            "subtotal": 25500000,
            "discount": 500000,
            "tax": 2500000,
            "shipping_cost": 75000,
            "total": 27575000,
            "payment_method": "Credit Card",
            "payment_status": "paid",
            "order_status": "ready_to_ship",
            "notes": "",
            "tracking_number": "",
            "courier": "",
            "timeline": [
                {
                    "status": "pending",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "user": "Admin Prasimax",
                    "notes": "Order created"
                },
                {
                    "status": "ready_to_ship",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "user": "Admin Prasimax",
                    "notes": "Order ready for shipping"
                }
            ],
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "order_number": "ORD-2024-00003",
            "customer_name": "Ahmad Rizki",
            "customer_email": "ahmad@email.com",
            "customer_phone": "083456789012",
            "shipping_address": "Jl. Thamrin No. 67, Jakarta Pusat",
            "billing_address": "Jl. Thamrin No. 67, Jakarta Pusat",
            "items": [
                {
                    "product_id": products[8]["id"],
                    "product_name": products[8]["name"],
                    "product_image": products[8]["images"][0],
                    "sku": products[8]["sku"],
                    "quantity": 2,
                    "unit_price": products[8]["price"],
                    "subtotal": products[8]["price"] * 2
                }
            ],
            "subtotal": 5000000,
            "discount": 0,
            "tax": 500000,
            "shipping_cost": 30000,
            "total": 5530000,
            "payment_method": "COD",
            "payment_status": "unpaid",
            "order_status": "pending",
            "notes": "Please call before delivery",
            "tracking_number": "",
            "courier": "",
            "timeline": [
                {
                    "status": "pending",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "user": "Admin Prasimax",
                    "notes": "Order created"
                }
            ],
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
    ]
    
    await db.orders.insert_many(sample_orders)
    print(f"✓ Created {len(sample_orders)} sample orders")
    
    print("\n🎉 Data seeding completed successfully!")
    print("\n📝 Login credentials:")
    print("   Email: admin@prasimax.com")
    print("   Password: admin123")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(seed_data())
