"""
为工程提供统一的绝对路径
"""
import os


def get_project_root() -> str:
    """获取当前工程文件的路径"""

    # 获取当前文件(path_tool.py)绝对路径
    current_path = os.path.abspath(__file__)
    # 获取当前文件所在文件夹(utils)的绝对路径
    current_file = os.path.dirname(current_path)
    # 获取utils所在文件夹(projetc)的绝对路径
    project_root = os.path.dirname(current_file)

    return project_root

def get_abs_path(relative_path: str) -> str:
    """输入文件相对路径，获取文件绝对路径"""

    project_root = get_project_root()

    return os.path.join(project_root, relative_path)


if __name__ == "__main__":
    
    print("文件路径:", get_abs_path(f"utils\path_tool.py"))