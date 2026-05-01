

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7845b0dadad1423f87760642a457ac4e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc2NTQ5NjksInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlNDdlLTA1MDEtN2UzMy05NmRmLWI4MzQxMjlmOTBjYyJdfSwicnciOnsibnMiOlsiMDE5ZGU0N2UtMDUwMS03ZTMzLTk2ZGYtYjgzNDEyOWY5MGNjIl19fSwicmlkIjoiYWYwMzIxZjMtYWVmNy00ZTZjLWI5YmMtNGM5MmJlOTIxOGM1In0.6pzu0av0gz1CaNwfppo--QQaI4tTx1V9tgO7WrMYaOEN8AKd7ctJfCAtglb44QB2kDhdvsLQM4btdq5pvHxZCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

