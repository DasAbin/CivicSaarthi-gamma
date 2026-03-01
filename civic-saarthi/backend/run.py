import uvicorn
import sys
from pathlib import Path

# Add parent directory to path for imports when running from root
if __name__ == "__main__":
    # If running from root directory, add it to path
    root_dir = Path(__file__).parent.parent
    if str(root_dir) not in sys.path:
        sys.path.insert(0, str(root_dir))
    
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
