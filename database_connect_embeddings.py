from dotenv import load_dotenv
import os
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base
from pgvector.sqlalchemy import Vector

load_dotenv(".env", override=True)

db_host = os.getenv("PG_HOST", "localhost")
db_port = os.getenv("PG_PORT", "5432")
db_user = os.getenv("PG_USER", "postgres")
db_password = os.getenv("PG_PASSWORD", "")
db_name = os.getenv("PG_DB", "rag_linkedin_db")

connection_url = f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

Base = declarative_base()

# Connect to PostgreSQL                                                                                                                                                                                                                     
def get_psql_session():
    engine = create_engine(connection_url)
    Base.metadata.create_all(engine)

    # Create a session
    Session = sessionmaker(bind=engine)
    return Session()

class TextEmbedding(Base):
    __tablename__ = 'text_embeddings'
    id = Column(Integer, primary_key=True, autoincrement=True)
    embedding = Column(Vector)
    content = Column(String)
    file_name = Column(String)
    sentence_number = Column(Integer)

    def __str__(self):
        return self.content + " " + str(self.id)
    
def insert_embeddings(embeddings, contents, file_names, session):
    for embedding, content, file_name in zip(embeddings, contents, file_names):
        new_embedding = TextEmbedding(embedding=embedding, content=content, file_name=file_name)
        session.add(new_embedding)
    session.commit()