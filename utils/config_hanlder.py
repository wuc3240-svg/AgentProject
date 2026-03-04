import yaml
from path_tool import get_abs_path

def load_rag_config(config_path: str = get_abs_path("config/rag.yml"), encoding: str = "utf-8"):
    with open(config_path, "r", encoding= encoding) as f:
        return yaml.load(f, Loader= yaml.FullLoader)