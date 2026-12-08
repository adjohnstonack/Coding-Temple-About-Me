from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker

# Create engine
engine = create_engine("sqlite:///product_catalog.db", echo=True)

# Base class
Base = declarative_base()


# Category model
class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    description = Column(String)

    def __repr__(self):
        return f"Category(id={self.id}, name='{self.name}')"


# Product model
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    in_stock = Column(Boolean, default=True)
    category_name = Column(String)

    def __repr__(self):
        return (
            f"Product(id={self.id}, name='{self.name}', "
            f"price={self.price}, in_stock={self.in_stock}, "
            f"category='{self.category_name}')"
        )


# Create tables
Base.metadata.create_all(engine)

# Create session
Session = sessionmaker(bind=engine)
session = Session()


# Insert categories
categories = [
    Category(name="Accessories", description="Computer accessories"),
    Category(name="Electronics", description="Electronic devices"),
    Category(name="Office Supplies", description="Office products")
]

session.add_all(categories)


# Insert products
products = [
    Product(name="Wireless Mouse", price=29.99, in_stock=True,
            category_name="Accessories"),
    Product(name="Mechanical Keyboard", price=89.99, in_stock=True,
            category_name="Accessories"),
    Product(name="USB-C Hub", price=34.99, in_stock=False,
            category_name="Accessories"),
    Product(name="Bluetooth Speaker", price=49.99, in_stock=True,
            category_name="Electronics"),
    Product(name="Notebook", price=4.99, in_stock=True,
            category_name="Office Supplies"),
    Product(name="Desk Lamp", price=24.99, in_stock=True,
            category_name="Office Supplies")
]

session.add_all(products)
session.commit()


# Query 1: All categories
print("\n--- ALL CATEGORIES ---")
for category in session.query(Category).all():
    print(category)


# Query 2: Products in stock
print("\n--- PRODUCTS IN STOCK ---")
for product in session.query(Product).filter(
        Product.in_stock == True).all():
    print(product)


# Query 3: Products under $50
print("\n--- PRODUCTS UNDER $50 ---")
for product in session.query(Product).filter(
        Product.price < 50).all():
    print(product)


session.close()