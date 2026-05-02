import os
from dotenv import load_dotenv

load_dotenv()
from pinecone import Pinecone

pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
stats = pc.Index(os.environ["PINECONE_INDEX_NAME"]).describe_index_stats()
print(stats)