

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-6c8c749fd58549e2832230dcb9cbff47-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY5MDcyNTEsInAiOnsicm9hIjp7Im5zIjpbIjkxY2MzMmIxLTMxZGYtNDJhMC1iOWMxLWVjMmFhYzA5NzBjMCJdfSwicnciOnsibnMiOlsiOTFjYzMyYjEtMzFkZi00MmEwLWI5YzEtZWMyYWFjMDk3MGMwIl19fSwicmlkIjoiMDg1YzRjZGUtOWMxNC00MWZlLTgxMjMtNzEyNTc4YWEzNDQwIn0.TcUMuUOTxfV4VyyZ9xKqWWAUi0bBA7by2UP-tYwKH6fOAXoaE3YgOcKAeokHMezAue5JCGRXs-EmM2Yj45blCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

