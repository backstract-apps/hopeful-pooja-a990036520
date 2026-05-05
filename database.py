

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d1a64acc9d75467ea9cac0d006b29656-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgwMTI1MTEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmOWNkLWJhMDEtN2UwNy1iYWEzLTdhZWJhYTRhZGExMyJdfSwicnciOnsibnMiOlsiMDE5ZGY5Y2QtYmEwMS03ZTA3LWJhYTMtN2FlYmFhNGFkYTEzIl19fSwicmlkIjoiNDZjYjI3YTAtYzYwZi00NDE1LWEyYTMtMWFhYmRjNjQxODVjIn0.eQlbgAnHIQuKV5GW6Po3M_ZpFyWQ6Kk4KLIDNw317JXqwsGZLgRH7aA-9NK8ujt2c5idDllFBzvccLcu37YHCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

