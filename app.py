from sqlalchemy import create_engine, Column, Integer, String, Boolean,  Numeric, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base,relationship

Base = declarative_base()

engine = create_engine('sqlite:///example.db')


class Product(Base):
    __tablename__ = 'product'
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    price = Column(Numeric(10,2))
    in_stock = Column(Boolean)

    category_id = Column(Integer, ForeignKey('category.id'))
    category = relationship('Category', backref='products')

class Category(Base):
    __tablename__ = 'category'
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    description = Column(String(255))

    product = relationship(Product, back_populates='category')

Session = sessionmaker(bind=engine)
session = Session()

Base.metadata.create_all(engine)

category = Category(name="Electronics", description="Electronics")
session.add(category)
session.commit()

product = Product(name="Smartphone", price=699.99, in_stock=True, category=category)
session.add(product)
session.commit()

for p in session.query(Product).all():
    print(f"Product: {p.name}, Category: {p.category.name}")




