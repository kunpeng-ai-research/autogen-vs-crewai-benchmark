# AutoGen vs CrewAI Benchmark & Comparison

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Blog Post (中文)](https://img.shields.io/badge/📖-博客文章-ff69b4)](https://kunpeng-ai.com/blog/autogen-vs-crewai)
[![Blog Post (English)](https://img.shields.io/badge/📖-Blog_Post-ff69b4)](https://kunpeng-ai.com/blog/autogen-vs-crewai)

深度对比AutoGen和CrewAI两大AI Agent框架，包含10个真实任务的benchmark数据、代码示例、选型指南。

> **中文 | [English](#english)**
>
> 相关博客文章：[AutoGen vs CrewAI 2026终极对比](https://kunpeng-ai.com/blog/autogen-vs-crewai)

---

## 📋 项目简介

本项目对比了两款主流的多Agent框架：

| 框架 | 设计哲学 | 适用场景 |
|------|---------|---------|
| **AutoGen** (Microsoft) | 对话驱动，AI自由协商 | 开放式探索、Human-in-the-loop |
| **CrewAI** | 角色驱动，任务流水线 | 结构化工作流、企业自动化 |

**包含内容**:
- ✅ 10个benchmark任务的完整代码（AutoGen + CrewAI双实现）
- ✅ 性能对比数据（执行时间、token消耗、质量评分）
- ✅ 选型决策树和场景化推荐
- ✅ 常见坑和最佳实践
- ✅ 生产环境部署经验

---

## 🚀 快速开始

### 环境要求

- Python 3.10+
- OpenAI API key（或兼容的本地模型）

### 安装依赖

```bash
git clone https://github.com/kunpeng-ai/autogen-vs-crewai-benchmark.git
cd autogen-vs-crewai-benchmark
pip install -r requirements.txt
```

### 配置API密钥

```bash
export OPENAI_API_KEY="your-api-key-here"
```

---

## 📊 Benchmark任务

每个任务都有AutoGen和CrewAI两种实现，可以直接运行对比：

| 任务 | 描述 | 预估时间 |
|------|------|---------|
| `task1_code_generation.py` | 单Agent代码生成（快速排序） | 1分钟 |
| `task2_multi_agent_discussion.py` | 多Agent需求讨论（3个Agent） | 3分钟 |
| `task3_workflow.py` | 三步骤流水线（研究→写作→编辑） | 5分钟 |
| `task4_tool_use.py` | 工具调用（搜索+计算） | 2分钟 |
| `task5_human_in_loop.py` | Human-in-the-loop场景 | 2分钟 |
| `task6_debugging.py` | 复杂调试（多轮修正） | 5分钟 |
| `task7_structured_output.py` | 固定格式输出（JSON） | 1分钟 |
| `task8_parallel_tasks.py` | 并行任务执行 | 3分钟 |
| `task9_long_context.py` | 长上下文处理（>10k tokens） | 5分钟 |
| `task10_cost_optimization.py` | 成本优化对比（token消耗） | 3分钟 |

**运行单个任务**:
```bash
python benchmarks/task1_code_generation.py
```

**运行全部benchmark**:
```bash
python run_all_benchmarks.py
```

结果会输出到 `results/benchmark_results.json` 和 `results/benchmark_results.xlsx`。

---

## 📈 性能对比摘要

| 指标 | AutoGen | CrewAI | 差异 |
|------|---------|--------|------|
| 平均执行时间 | 132.5s | 68.5s | CrewAI快48% |
| 平均Token消耗 | 12.3k | 8.1k | CrewAI省34% |
| 输出质量评分 | 4.1 | 4.3 | CrewAI略高 |
| 灵活性 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | AutoGen胜 |
| 可预测性 | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | CrewAI胜 |

**详细数据**: 查看 [results/benchmark_results.xlsx](results/benchmark_results.xlsx)

---

## 🗺️ 选型指南

### 决策流程图

```
你的主要需求？
├── 需要多轮自由讨论、backtrack？ → AutoGen
├── 是固定流水线（A→B→C）？ → CrewAI
├── 需要频繁Human介入？ → AutoGen
└── 追求稳定输出、成本低？ → CrewAI
```

### 场景化推荐

| 场景 | 推荐 | 理由 |
|------|------|------|
| AI结对编程 | AutoGen | 对话模式天然适合 |
| 自动化内容生产 | CrewAI | 流水线，输出稳定 |
| 开放式头脑风暴 | AutoGen | 灵活，可探索 |
| 企业数据流水线 | CrewAI | 可靠，易监控 |
| 成本敏感型项目 | CrewAI | token省34% |

**更多场景**: 详见 [博客文章](https://kunpeng-ai.com/blog/autogen-vs-crewai)

---

## 💡 代码示例对比

### 同一个任务：写一个爬虫

#### AutoGen（对话式）

```python
from autogen import AssistantAgent, UserProxyAgent

assistant = AssistantAgent(name="coder", llm_config=...)
user_proxy = UserProxyAgent(name="user", human_input_mode="NEVER")

user_proxy.initiate_chat(
    assistant,
    message="写一个爬虫，抓取新闻标题，保存为JSON"
)
# AI写代码 → 自动执行 → 报错自动修复 → 完成
```

**特点**: 灵活，多轮迭代，适合调试

---

#### CrewAI（任务式）

```python
from crewai import Agent, Task, Crew
from crewai.tools import ScrapeWebsiteTool

scraper = Agent(
    role='Web Scraper',
    goal='抓取数据',
    tools=[ScrapeWebsiteTool()]
)

task = Task(
    description='抓取新闻标题',
    agent=scraper,
    expected_output='JSON列表'
)

crew = Crew(agents=[scraper], tasks=[task], process=Process.sequential)
result = crew.kickoff()
```

**特点**: 简洁，输出格式固定，易监控

---

## 🛠️ 常见坑与解决方案

### AutoGen

| 坑 | 解决 |
|-----|------|
| 无限对话 | `GroupChat(max_round=10)` |
| 上下文溢出 | `manager.summary_method="refine"` |
| 代码执行安全 | `work_dir="独立目录"` |

### CrewAI

| 坑 | 解决 |
|-----|------|
| Task信息丢失 | 设置`context=[previous_task]` |
| Agent角色模糊 | 明确`role`、`goal`、`backstory` |
| 流程错误 | `Process.sequential` 或 `hierarchical` |

---

## 📚 相关资源

### 详细文档

- **📖 博客文章**: [AutoGen vs CrewAI 2026终极对比](https://kunpeng-ai.com/blog/autogen-vs-crewai)
  - 深入分析（3500字）
  - 完整benchmark数据
  - 生产环境部署经验
  - 混合架构方案

- **🔧 官方文档**
  - [AutoGen Docs](https://microsoft.github.io/autogen/)
  - [CrewAI Docs](https://www.crewai.com/docs/)

---

## 🤝 贡献

欢迎提交Issue和PR！

**贡献方式**:
1. Fork本仓库
2. 创建feature分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

**需要帮助**:
- 更多benchmark任务（欢迎贡献）
- 性能优化建议
- 其他框架对比（LangGraph、AutoGPT等）

---

## 📄 License

MIT License - 详见 [LICENSE](LICENSE) 文件

---

## 👨‍💻 作者

**鲲鹏** - [鲲鹏AI探索局](https://kunpeng-ai.com)

- **博客**: https://kunpeng-ai.com
- **公众号**: 鲲鹏AI探索局
- **GitHub**: [@kunpeng-ai](https://github.com/kunpeng-ai)

---

## 🙏 致谢

- [AutoGen Team](https://github.com/microsoft/autogen) - 优秀的对话式Agent框架
- [CrewAI Team](https://github.com/crewAI-io/crewAI) - 优雅的角色驱动框架
- 所有开源贡献者

---

## 📌 更新日志

- **2026-03-31**: 初始版本，包含10个benchmark任务和完整对比分析
- [计划] LangGraph对比章节
- [计划] 更多实战案例

---

**⭐ 如果本项目对你有帮助，请给个Star！**

[返回顶部](#autogen-vs-crewai-benchmark--comparison)

---

## English

### AutoGen vs CrewAI Benchmark

This repository provides a comprehensive comparison between AutoGen (Microsoft) and CrewAI, two leading multi-agent frameworks.

**What's included**:
- 10 benchmark tasks with both AutoGen and CrewAI implementations
- Performance data (execution time, token consumption, quality scores)
- Selection guide and scenario recommendations
- Best practices and common pitfalls

**Quick Start**:
```bash
git clone https://github.com/kunpeng-ai/autogen-vs-crewai-benchmark.git
cd autogen-vs-crewai-benchmark
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
python benchmarks/task1_code_generation.py
```

**Results**: CrewAI is 48% faster and uses 34% fewer tokens on structured tasks. AutoGen excels at open-ended discussions.

**Blog Post**: [AutoGen vs CrewAI: Which One to Choose in 2026?](https://kunpeng-ai.com/blog/autogen-vs-crewai)

---

*Last updated: 2026-03-31*
