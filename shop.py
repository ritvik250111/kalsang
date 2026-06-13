from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# Database Setup
engine = create_engine("sqlite:///shop.db")

Base = declarative_base()

Session = sessionmaker(bind=engine)
session = Session()


# User Table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)

    orders = relationship("Order", back_populates="user")


# Product Table
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Integer)

    orders = relationship("Order", back_populates="product")


# Order Table
class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"))

    quantity = Column(Integer)

    # Bonus
    status = Column(Boolean, default=False)

    user = relationship("User", back_populates="orders")
    product = relationship("Product", back_populates="orders")


# Create Tables
Base.metadata.create_all(engine)




user1 = User(name="Rohit", email="rohit@gmail.com")
user2 = User(name="Priya", email="priya@gmail.com")

session.add_all([user1, user2])
session.commit()




product1 = Product(name="Laptop", price=50000)
product2 = Product(name="Phone", price=25000)
product3 = Product(name="Headphones", price=3000)

session.add_all([product1, product2, product3])
session.commit()




order1 = Order(
    user_id=user1.id,
    product_id=product1.id,
    quantity=1,
    status=True
)

order2 = Order(
    user_id=user1.id,
    product_id=product2.id,
    quantity=2,
    status=False
)

order3 = Order(
    user_id=user2.id,
    product_id=product3.id,
    quantity=3,
    status=False
)

order4 = Order(
    user_id=user2.id,
    product_id=product1.id,
    quantity=1,
    status=True
)

session.add_all([order1, order2, order3, order4])
session.commit()




print("\n--- ALL USERS ---")

users = session.query(User).all()

for user in users:
    print(user.id, user.name, user.email)


print("\n--- ALL PRODUCTS ---")

products = session.query(Product).all()

for product in products:
    print(product.name, product.price)



print("\n--- ALL ORDERS ---")

orders = session.query(Order).all()

for order in orders:
    print(
        f"User: {order.user.name}, "
        f"Product: {order.product.name}, "
        f"Quantity: {order.quantity}"
    )




phone = session.query(Product).filter_by(name="Phone").first()

if phone:
    phone.price = 28000
    session.commit()

print("\nPhone price updated.")



print("\n--- NOT SHIPPED ORDERS ---")

pending_orders = session.query(Order).filter_by(status=False).all()

for order in pending_orders:
    print(
        f"Order ID: {order.id}, "
        f"User: {order.user.name}, "
        f"Product: {order.product.name}"
    )




print("\n--- ORDER COUNT PER USER ---")

users = session.query(User).all()

for user in users:
    print(f"{user.name}: {len(user.orders)} orders")




user = session.query(User).filter_by(id=2).first()

if user:
    session.delete(user)
    session.commit()

print("\nUser with ID 2 deleted.")


print("\nProgram completed successfully.")