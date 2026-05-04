

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-59f49cd8cf9242b8a97cacf948e024f9-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc5MDg0NjgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmMzlhLTI2MDEtN2QyYy1iYmUzLWI1NzMzMDkwMzhmMSJdfSwicnciOnsibnMiOlsiMDE5ZGYzOWEtMjYwMS03ZDJjLWJiZTMtYjU3MzMwOTAzOGYxIl19fSwicmlkIjoiM2M5ZGE2YTgtMTFmMi00OGUyLWI1ODItMDY0ZjI0ZDk2MjBjIn0.6wa_-X9AAoN0R5Q0xqGs-uV5qpiYH42ojqXiGAByoegedWjnFhkAylIb1kjtYPaZcxWXjpW6izV_02AZxUDzBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

