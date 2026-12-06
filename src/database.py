from sqlalchemy import create_engine
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String

from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///database/credit_risk.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


class Prediction(Base):

    __tablename__ = "predictions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    age = Column(Integer)

    income = Column(Float)

    loan_amount = Column(Float)

    credit_score = Column(Integer)

    probability_default = Column(Float)

    risk_band = Column(String)

    decision = Column(String)


Base.metadata.create_all(
    bind=engine
)

print("Database Created Successfully")
