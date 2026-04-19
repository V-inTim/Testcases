import os
from pathlib import Path
from dotenv import load_dotenv


base_dir = Path(__file__).parent.parent
env_file = base_dir / '.env'

load_dotenv(env_file)

DATABASE_URL = os.getenv('DATABASE_URL')
