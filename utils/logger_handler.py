"""
日志内容创建
"""
import logging
import os
from utils.path_tool import get_abs_path
from datetime import datetime


# log日志保存的根目录的路径
LOG_ROOT = get_abs_path("Logs")


# 没有则创建该文件夹
os.makedirs(LOG_ROOT, exist_ok= True)

# 日志格式信息
DEFAULT_LOG_FORMAT = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
)

def get_logger(
        name: str = "project",
        console_level: int = logging.INFO,
        file_level: int = logging.DEBUG,
        log_file = None
) -> logging.Logger:
    
    # 创建日志管理器
    logger = logging.getLogger(name)
    # 设置日志级别
    logger.setLevel(logging.DEBUG)

    # 避免重复创建handler
    if logger.handlers:
        return logger
    

    # 控制台handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(console_handler)

    # 文件handler
    if not log_file:
        # 日志文件路径
        log_file = os.path.join(LOG_ROOT, f"{name}_{datetime.now().strftime('%Y%m%d')}.log")

    file_handler = logging.FileHandler(log_file, encoding= 'utf-8')
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(file_handler)

    return logger


# 快捷获取日志管理器

logger = get_logger()

if __name__ == "__main__":
    logger.info("信息日志")
    logger.error("错误日志")
    logger.warning("警告日志")
    logger.debug("调试日志")