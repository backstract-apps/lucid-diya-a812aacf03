

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-58d4644369304afda4bbe4146a83dbdb-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwMjQyMzcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0N2IwLTVmMDEtNzAzYS04YmMxLTMzMDA1NWE0NWQ2ZiJdfSwicnciOnsibnMiOlsiMDE5ZDQ3YjAtNWYwMS03MDNhLThiYzEtMzMwMDU1YTQ1ZDZmIl19fSwicmlkIjoiODRjYTVkZDAtYTFjMC00ZGVjLTkzMzEtMzQyMDg2NTkzZDM0In0.E-Yky_KTmZrWbMAd4mmar6c14sBRyK4dGN4GYO9CfVbJOb6AB84BmkeYu8DuEh9U9YczPQqSLrNsH9kQDRsJCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

