from langchain_chroma import Chroma
from utils.config_hanlder import chroma_conf
from utils.path_tool import get_abs_path
from model.factory import embedding_model
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from utils.file_hanlder import txt_loader, pdf_loader, listdir_with_allowed_type, get_file_md5_hex
from utils.logger_handler import logger

class VectorStoreService:
    def __init__(self):
        self.vector_store = Chroma(
            collection_name= chroma_conf["collection_name"],
            embedding_function= embedding_model,
            persist_directory= get_abs_path(chroma_conf["persist_directory"])
        )

        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size = chroma_conf["chunk_size"],
            chunk_overlap = chroma_conf["chunk_overlap"],
            separators= chroma_conf["separators"],
            length_function = len
        )
    
    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs= {"k": chroma_conf["k"]})
    
    def load_document(self):
        """
        从数据文件夹内获取数据文件，转为向量并存入数据库
        """
        def check_mdf_hex(md5_for_check: str) -> bool:
            """
            检查传入的MD5是否已经存在于记录的MD5文件中
            不存在返回false，存在返回true
            """
            if not os.path.exists(get_abs_path(chroma_conf["md5_hex_store"])):
                open(get_abs_path(chroma_conf["md5_hex_store"]), "w", encoding="utf-8").close()
                return False
            
            with open(get_abs_path(chroma_conf["md5_hex_store"]), "r", encoding="utf-8") as f:
                for line in f.readlines():
                    line = line.strip()
                    if line == md5_for_check:
                        return True
                return False
        def save_md5(md5_for_check):
            with open(get_abs_path(chroma_conf["md5_hex_store"]), "a", encoding="utf-8") as f:
                f.write(md5_for_check + "\n")
        def get_file_documents(filepath: str) -> list:
            if filepath.endswith('txt'):
                return txt_loader(filepath)
            if filepath.endswith('pdf'):
                return pdf_loader(filepath)
            return []
        
        allowed_file_path: tuple[str] = listdir_with_allowed_type(
            dirpath= get_abs_path(chroma_conf["data_path"]),
            allowed_type= tuple(chroma_conf["allow_knowledge_file_type"])
        )

        for path in allowed_file_path:
            md5_hex = get_file_md5_hex(path)

            if check_mdf_hex(md5_hex):
                logger.info(f'[加载数据]{path}已经被加载入数据中，跳过')
                continue

            try:
                documents = get_file_documents(path)
                if not documents:
                    logger.warning(f'[加载数据库]{path}内无有效内容，跳过')
                    continue

                split_document = self.spliter.split_documents(documents)

                if not split_document:
                    logger.warning(f'[加载数据库]{path}分片后内无有效内容，跳过')
                    continue
                # 记入数据库
                self.vector_store.add_documents(split_document)
                # 记入MD5.txt
                save_md5(md5_hex)

                logger.info(f'[加载数据库]{path}内容加载成功')

            except Exception as e:
                # exc_info= True使得logger记录详细报错堆栈
                logger.error(f'[加载数据库]{path}内容加载失败，{str(e)}', exc_info= True)

if __name__ == "__main__":
    vs = VectorStoreService()

    vs.load_document()

    retriever = vs.get_retriever()

    res = retriever.invoke("懂你意思")

    for r in res:
        print(r.page_content)
        print("="*20)