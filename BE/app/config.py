from dotenv import load_dotenv
import os
load_dotenv()





class Config():
    DB_URL = ""
    @staticmethod
    def init():
        DB_URL = os.getenv('DB_URL')
        Config.DB_URL = DB_URL






