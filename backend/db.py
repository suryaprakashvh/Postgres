import uuid
from sqlalchemy import create_engine, Column, Integer, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from backend.config import DATABASE_URL


engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class PDFReport(Base):
    __tablename__ = "pdf_reports"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    total_words_old = Column(Integer, nullable=False)
    total_words_new = Column(Integer, nullable=False)
    changed_words = Column(Integer, nullable=False)
    unchanged_words = Column(Integer, nullable=False)
    is_changed = Column(Boolean, nullable=False)

def init_db():
    Base.metadata.create_all(bind=engine)
