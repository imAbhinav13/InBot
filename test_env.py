from dotenv import load_dotenv
import sounddevice
import scipy
import googletrans
import gtts
import chromadb
import hnswlib
import faster_whisper
import langchain

print("✅ python-dotenv loaded")
print("✅ sounddevice version:", sounddevice.__version__)
print("✅ scipy version:", scipy.__version__)
print("✅ googletrans version:", googletrans.__version__)
print("✅ gTTS version:", gtts.__version__)
print("✅ chromadb version:", chromadb.__version__)
print("✅ hnswlib version:", hnswlib.__version__)
print("✅ faster-whisper version:", faster_whisper.__version__)
print("✅ langchain version:", langchain.__version__)

# Try creating a ChromaDB client (hnswlib will be used internally)
client = chromadb.Client()
#print("✅ ChromaDB client created:", type(client).__name__)   -->Dosent run as hnswlib doesn’t actually define a __version__ attribute

print("\n🎉 Environment OK — all core packages are importable.")
