"""
Vercel serverless function handler for Member Tracker FastAPI app.
"""
import sys
from pathlib import Path

from mangum import Mangum

# Add parent directory to path so we can import member_tracker
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from member_tracker.main import app

handler = Mangum(app, lifespan="off")
