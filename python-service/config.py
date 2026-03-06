import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    NODE_API_BASE_URL = os.getenv('NODE_API_BASE_URL', 'http://localhost:3000')
    NODE_API_TOKEN = os.getenv('NODE_API_TOKEN', '')
    PDF_OUTPUT_DIR = os.getenv('PDF_OUTPUT_DIR', './reports')
    
    @classmethod
    def ensure_pdf_dir(cls):
        os.makedirs(cls.PDF_OUTPUT_DIR, exist_ok=True)
