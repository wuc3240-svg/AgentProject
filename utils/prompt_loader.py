from utils.path_tool import get_abs_path
from utils.config_hanlder import prompts_conf
from utils.logger_handler import logger


def load_system_prompt():
    """
    加载系统提示词
    """
    try:
        system_prompt_path = get_abs_path(prompts_conf["main_prompt_path"])
    except KeyError as e:
        logger.error(f'[load_system_prompt]在yaml配置中关于main_prompt_path的配置错误')
        raise e
    try:
        return open(system_prompt_path, "r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f'[load_system_prompt]提示词的解析出错，{str(e)}')
        raise e
    
def load_rag_prompt():
    """
    加载rag提示词
    """
    try:
        rag_prompt_path = get_abs_path(prompts_conf["rag_summarize_prompt_path"])
    except KeyError as e:
        logger.error(f'[load_rag_prompt]在yaml配置中关于rag_summarize_prompt_path的配置错误')
        raise e
    try:
        return open(rag_prompt_path, "r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f'[load_rag_prompt]提示词的解析出错，{str(e)}')
        raise e
    
def load_report_prompt():
    """
    加载report提示词
    """
    try:
        system_prompt_path = get_abs_path(prompts_conf["report_prompt_path"])
    except KeyError as e:
        logger.error(f'[load_report_prompt]在yaml配置中关于report_prompt_path的配置错误')
        raise e
    try:
        return open(system_prompt_path, "r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f'[load_report_prompt]提示词的解析出错，{str(e)}')
        raise e
    
if __name__ == "__main__":
    print(load_rag_prompt())