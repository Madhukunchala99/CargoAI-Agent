import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"backend"))
from app.db import Repository
from app.knowledge import build_index
if __name__=="__main__":print("Indexed",build_index(Repository()),"chunks")
