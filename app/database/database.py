from sqlmodel import create_engine , Session
from app.config import Config

engine = create_engine(Config.DB_URL)

def get_session():
    yield Session(engine) 
