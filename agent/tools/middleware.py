from langchain.tools.tool_node import ToolCallRequest
from langchain.agents.middleware import wrap_tool_call, before_model, dynamic_prompt
from langchain.agents.middleware import ModelRequest
from typing import Callable
from langchain_core.messages import ToolMessage
from langgraph.types import Command
from utils.logger_handler import logger
from langchain.agents import AgentState
from langgraph.runtime import Runtime
from utils.prompt_loader import load_system_prompt, load_report_prompt


@wrap_tool_call
def monitor_tool(
    # 请求数据的封装
    request: ToolCallRequest,
    # 执行的函数本身
    hanlder: Callable[[ToolCallRequest], ToolMessage | Command]
) -> ToolCallRequest | Command: # 调用工具时输出日志
    logger.info(f"[tool monitor]执行工具：{request.tool_call['name']}")
    logger.info(f"[tool monitor]传入参数：{request.tool_call['args']}")

    try:
        res = hanlder(request)
        logger.info(f"[tool monitor]工具{request.tool_call['name']}调用成功")

        if request.tool_call['name'] == "fill_cotext_for_report":
            request.runtime.context["report"] = True

        return res
    except Exception as e:
        logger.error(f"[tool monitor]工具{request.tool_call['name']}调用失败，原因：{str(e)}")
        raise e
    
@before_model
def log_before_model(
    # 整个Agent智能体中的状态记录
    state: AgentState,
    # 整个执行过程中的上下文信息
    runtime: Runtime
): # 模型调用前输出日志
    logger.info(f"[log_before_model]即将调用模型,带有{len(state['messages'])}条信息")
    logger.debug(f"[log_before_model]{type(state['messages'][-1]).__name__} | {state['messages'][-1].content.strip()}")
    return None


@dynamic_prompt # 每一次生成提示词前调用该函数
def report_prompt_switch(request: ModelRequest): # 动态切换提示词
    is_report = request.runtime.context.get("report", False)

    if is_report:
            return load_report_prompt()
    return load_system_prompt()