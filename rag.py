from langchain_community.embeddings import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.runnables import RunnablePassthrough

from vector_stores import VectorStoreService

def print_prompt(prompt):
    print("="*20)
    print(prompt.to_string())
    print("="*20)

    return prompt


class RagService(object):
    def __init__(self):

        self.vector_service = VectorStoreService(
            embedding=OpenAIEmbeddings(model="text-embedding-3-small")
        )
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", "Please use my reference for questions. Use simple and professional language. reference: {context}."),
            ("user", "please answer questions: {input}"),

        ])
        self.chat_model = ChatTongyi(model="text-embedding-3-small")
        self.chain = self.__get_chain()



    def __get_chain(self):
        retriever = self.vector_service.get_retriever()

        def format_document(docs: list[Document]):
            if not docs:
                return "no related documents"
            formatted_str = ""
            for doc in docs:
                formatted_str += f"doc segments: {doc.page_content}\n metadata: {doc.metadata} \n\n"

            return formatted_str

        chain = (
            {
                "input": RunnablePassthrough(),
                "context": retriever | format_document
            } | self.prompt_template | print_prompt |self.chat_model | StrOutputParser()
        )
        return chain

if __name__ == "__main__":
    res = RagService().chain.invoke("thai food recommendations")
    print(res)