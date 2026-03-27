# AgentProject：扫地机器人智能客服（ReAct + RAG）

一个基于 LangChain 的智能客服示例项目，面向扫地机器人/扫拖一体机器人场景。  
项目将 **ReAct 工具调用** 与 **RAG 检索增强** 结合，支持：

- 常见问答与专业建议（RAG）
- 报告场景的动态提示词切换（中间件）
- Streamlit 对话页面快速体验
- 外部 CSV 使用记录查询

---

## 1. 功能概览

### 1.1 核心能力

- 基于 `create_agent` 的 ReAct 智能体执行链路
- 工具集支持：
	- 知识检索总结：`rag_summarize`
	- 天气查询：`get_wether`
	- 用户信息：`get_user_id` / `get_user_location`
	- 外部记录查询：`get_external_data`
	- 报告流程触发：`fill_cotext_for_report`
- 通过中间件实现：
	- 工具调用日志监控
	- 模型调用前日志
	- 报告场景动态切换提示词（普通客服 Prompt / 报告 Prompt）

### 1.2 RAG 能力

- 向量库：Chroma（本地持久化）
- 文档切分：`RecursiveCharacterTextSplitter`
- Embedding 模型：DashScope `text-embedding-v4`
- 文档增量入库：基于 MD5 去重（记录在 `md5.text`）

---

## 2. 技术栈

- Python 3.11+
- LangChain 1.x
- langchain-chroma
- langchain-community
- DashScope（通义模型与向量）
- Streamlit

依赖定义见 `pyproject.toml`。

---

## 3. 项目结构

```text
AgentProject/
├─ app.py                        # Streamlit 对话入口
├─ test.py                       # 命令行流式输出测试
├─ config/
│  ├─ rag.yml                    # 模型配置
│  ├─ chroma.yml                 # 向量库配置
│  ├─ prompts.yml                # 提示词路径配置
│  └─ agent.yml                  # 业务配置（外部数据路径）
├─ prompts/
│  ├─ main_prompt.txt            # 普通客服系统提示词
│  ├─ rag_summarize.txt          # RAG 总结提示词
│  └─ report_prompt.txt          # 报告生成提示词
├─ agent/
│  ├─ react_agent.py             # Agent 组装与执行
│  └─ tools/
│     ├─ agent_tools.py          # 全部工具定义
│     └─ middleware.py           # 中间件（日志/动态提示词）
├─ rag/
│  ├─ vector_store.py            # 文档加载、切分、入库
│  └─ rag_service.py             # 检索 + 总结链路
├─ model/factory.py              # Chat / Embedding 模型工厂
├─ utils/                        # 配置、路径、日志、文件处理
├─ data/                         # 知识库原始资料与外部CSV数据
├─ chroma_db/                    # Chroma 持久化目录
└─ Logs/                         # 日志目录
```

---

## 4. 快速开始

## 4.1 环境准备

- Python >= 3.11
- 建议使用虚拟环境
- 需要可用的 DashScope API Key（用于通义模型）

### Windows PowerShell 示例

```powershell
# 进入项目目录
cd AgentProject

# 创建并激活虚拟环境
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 安装依赖
pip install -U pip
pip install dashscope langchain langchain-chroma langchain-community langchain-ollama pypdf streamlit pyyaml
```

如果你使用 uv，也可以：

```powershell
uv sync
```

### 配置 API Key

```powershell
# 当前终端临时生效
$env:DASHSCOPE_API_KEY="你的Key"
```

---

## 4.2 初始化向量库（首次必做）

将知识文件放入 `data/`（支持 `txt` / `pdf`），然后执行：

```powershell
python rag/vector_store.py
```

说明：

- 已处理文件会记录 MD5 到 `md5.text`
- 下次执行会自动跳过未变化文件

---

## 4.3 启动方式

### 方式A：Web 聊天界面（推荐）

```powershell
streamlit run app.py
```

### 方式B：命令行快速测试

```powershell
python test.py
```

---

## 5. 配置说明

### 5.1 模型配置（`config/rag.yml`）

- `chat_model_name`：对话模型名（默认 `qwen3-max`）
- `embedding_model_name`：向量模型名（默认 `text-embedding-v4`）

### 5.2 向量库配置（`config/chroma.yml`）

- `persist_directory`：向量库持久化目录
- `k`：检索返回条数
- `chunk_size` / `chunk_overlap`：分片策略
- `data_path`：知识文件目录
- `allow_knowledge_file_type`：允许文件类型

### 5.3 提示词配置（`config/prompts.yml`）

- `main_prompt_path`：普通客服 Prompt
- `rag_summarize_prompt_path`：RAG 总结 Prompt
- `report_prompt_path`：报告生成 Prompt

### 5.4 外部数据配置（`config/agent.yml`）

- `external_data_path`：外部 CSV 路径（默认 `data/external/records.csv`）

---

## 6. 执行流程（简版）

1. 用户输入问题
2. `ReactAgent` 基于系统 Prompt 推理并决定是否调用工具
3. 若走知识问答：`rag_summarize` 调用检索器并总结回答
4. 若走报告场景：调用 `fill_cotext_for_report` 后，中间件切换至报告 Prompt
5. 结果以流式方式返回（Web 或 CLI）

---

## 7. 常见问题排查

### 7.1 模型调用失败 / 鉴权失败

- 检查是否已设置 `DASHSCOPE_API_KEY`
- 检查网络是否可访问 DashScope

### 7.2 检索不到知识内容

- 确认 `data/` 中有有效 `txt/pdf` 文件
- 先执行 `python rag/vector_store.py` 完成入库
- 检查 `config/chroma.yml` 的 `data_path` 和 `persist_directory`

### 7.3 外部数据报错（找不到文件）

- 检查 `config/agent.yml` 的 `external_data_path`
- 确保 CSV 文件存在且编码为 UTF-8

### 7.4 日志查看

- 运行日志保存在 `Logs/`，文件名按日期滚动

---

## 8. 开发建议

- 新增工具时，同步更新：
	- `agent/tools/agent_tools.py`
	- 系统提示词（工具说明）
	- 必要中间件逻辑
- 调整 RAG 效果优先关注：
	- 分片参数（`chunk_size`, `chunk_overlap`）
	- 检索条数 `k`
	- `rag_summarize.txt` 的总结约束

