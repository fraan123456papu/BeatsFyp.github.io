import os

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
ALLOWED_EXTENSIONS = {'mp3', 'wav'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'beatsfyp.db')
