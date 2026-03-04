import os
import hashlib
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader, TextLoader

def get_file_md5_hex(filepath: str) -> str:
    """
    获取文件的MD5十六进制字符串
    """
    if not os.path.exists(filepath):
        logger.error(f"[md5计算]文件{filepath}不存在")
        return None
    
    if not os.path.isfile(filepath):
        logger.error(f"[md5计算]路径{filepath}是文件夹不是文件")
        return None
    
    md5_obj = hashlib.md5()
    
    chunk_size = 4096  # 进行4kb的切片
    try:
        with open(filepath, "rb") as f:
            chunk = f.read(chunk_size)
            while chunk:
                md5_obj.update(chunk)
                chunk = f.read(chunk_size)
            md5_hex = md5_obj.hexdigest()
            return md5_hex
    except Exception as e:
        logger.error(f"[md5计算]文件{filepath}出现异常{str(e)}")
        return None

def listdir_with_allowed_type(dirpath: str, allowed_type: tuple[str]) -> tuple[str]:
    """
    传入文件夹的绝对路径，以及允许的文件类型
    返回文件夹内允许的文件的文件路径列表
    """
    filepaths = []
    if not os.path.isdir(dirpath):
        logger.error(f"[获取文件夹内允许文件列表]路径{dirpath}不是文件夹")
        return None
    
    for f in os.listdir(dirpath):
        if f.endswith(allowed_type):
            filepaths.append(os.path.join(dirpath, f))  # 获取文件的路径列表而不只是文件名列表
    return tuple(filepaths)

def pdf_loader(filepath: str, passwd= None) -> list[Document]:
    return PyPDFLoader(filepath, passwd).load()

def txt_loader(filepath: str) -> list[Document]:
    return TextLoader(filepath, encoding= "utf-8").load()