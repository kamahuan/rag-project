import os

print(f"DEBUG: OPENAI_API_KEY = {os.getenv('OPENAI_API_KEY')}")

from langchain_chroma import Chroma
import config_data as config
from langchain_openai import OpenAIEmbeddings


class VectorStoreService(object):
    def __init__(self, embedding):
        self.embedding = embedding
        self.vector_store = Chroma(
            collection_name = config.collection_name,
            embedding_function = self.embedding,
            persist_directory=config.persist_directory,
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": config.similarity_threshold})


if __name__ == "__main__":
    retriever = VectorStoreService(OpenAIEmbeddings(model="text-embedding-3-small")).get_retriever()
    res = retriever.invoke("what do you think of Harry?")
    print(res)