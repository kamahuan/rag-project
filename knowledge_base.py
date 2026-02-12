import os
import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime

# check if the string has already been processed
def check_md5(md5_str: str):
    if not os.path.exists(config.md5_path):
        open(config.md5_path, 'w', encoding='utf-8').close()
        return False
    else:
        for line in open(config.md5_path, 'r', encoding='utf-8').readlines():
            line = line.strip()
            if md5_str == line:
                return True
    return False


def save_md5(md5_str: str):
    with open(config.md5_path, 'a', encoding='utf-8') as f:
        f.write(md5_str + '\n')


def get_string_md5(input_str: str, encoding='utf-8'):
    str_bytes = input_str.encode(encoding=encoding)
    md5_obj = hashlib.md5()
    md5_obj.update(str_bytes)
    return md5_obj.hexdigest()

    pass


class KnowledgeBaseService(object):
    def __init__(self):
        # create the local dir if not exist
        os.makedirs(config.persist_directory, exist_ok = True)
        self.chroma = Chroma(
            collection_name=config.collection_name,
            embedding_function=OpenAIEmbeddings(model="text-embedding-3-small"),
            persist_directory = config.persist_directory
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size = config.chunk_size,
            chunk_overlap= config.chunk_overlap, #duplicated chars between 2 continuous chunks
            separators = config.separators,
            #lens_function = len,
        )

# turn the string into vector and store in the vector DB
    def upload_by_str(self, data, file):
        md5_hex = get_string_md5(data)
        if check_md5(md5_hex):
            return "the context has already been uploaded"
        if len(data) > config.max_split_char_number:
            knowledge_chunks: list[str] = self.spliter.split_text(data)
        else:
            knowledge_chunks: list[str] = [data]

        metadata = {
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }


        self.chroma.add_texts(
            knowledge_chunks,
            metadatas= [metadata for _ in knowledge_chunks],
        )
        save_md5(md5_hex)
        return "successfully uploaded"







if __name__ == '__main__':
    service = KnowledgeBaseService()
    service.upload_by_str("water", "testfile.txt")






