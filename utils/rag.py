from utils import rag

# Build/load KB in DuckDB mode
rag.build_or_load_db("data/Knowledge Base.txt")

# Test retrieval
print(rag.retrieve("financial problem"))
