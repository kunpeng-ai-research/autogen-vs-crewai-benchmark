# AutoGen vs CrewAI 研究资料

**日期**: 2026-03-31
**目标**: 撰写深度对比文章

---

## 官方文档核心信息

### AutoGen (by Microsoft)

**核心特点**:
- 基于conversation的多Agent框架
- 支持Human-in-the-Loop
- 自动终止条件（when to stop）
- 内置代码执行（CodeExecutor）
- 模型agnostic（支持OpenAI、Claude、本地模型等）

**关键概念**:
- AssistantAgent: 可以写代码、执行代码、调用工具
- UserProxyAgent: 代表用户，可以执行代码、提供反馈
- GroupChat: 多Agent对话管理
- RoundRobinGroupChat / SelectorGroupChat

**最新版本**: v0.2.x（2025年）
**许可证**: MIT
**GitHub**: microsoft/autogen

---

### CrewAI

**核心特点**:
- 基于role的Agent框架（每个Agent有明确角色）
- 任务驱动（Task-based workflow）
- 流程控制（Sequential/Hierarchical/Consensual）
- 内置工具系统（Tools）
- 强调"cooperation over conversation"

**关键概念**:
- Agent: 有role、goal、backstory的独立Agent
- Task: 需要完成的具体任务，分配给Agent
- Process: 任务执行流程（Sequential/Hierarchical）
- Crew: Agent + Task的集合
- Tools: 可调用工具（搜索、计算、API等）

**最新版本**: v0.70+（2025年）
**许可证**: MIT
**GitHub**: crewAI-io/crewAI

---

## 核心差异对比

| 维度 | AutoGen | CrewAI |
|------|---------|--------|
| **哲学** | 对话驱动（conversation-based） | 角色驱动（role-based） |
| **Agent定义** | AssistantAgent（能力导向） | Agent（角色+目标+背景） |
| **协作方式** | 多轮对话自动协商 | 任务分解+顺序/层级执行 |
| **适用场景** | 开放式讨论、代码协作、需要人类介入 | 明确角色分工、结构化任务、工作流 |
| **学习曲线** | 中等（概念直观） | 较低（role-based更自然） |
| **灵活性** | 高（任意对话模式） | 中（流程相对固定） |
| **可预测性** | 低（对话可能跑偏） | 高（流程控制强） |
| **代码执行** | 内置CodeExecutor | 需自定义Tool |
| **Human-in-loop** | 原生支持 | 可通过Task手动介入 |
| **社区生态** | 微软支持，较成熟 | 快速增长，文档友好 |

---

## 代码示例对比

### 示例1：简单的代码生成任务

**AutoGen**:
```python
from autogen import AssistantAgent, UserProxyAgent, GroupChat, GroupChatManager

# 定义Agent
assistant = AssistantAgent(
    name="coder",
    llm_config={"config_list": [{"model": "gpt-4"}]}
)
user_proxy = UserProxyAgent(
    name="user",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=10
)

# 多Agent对话
groupchat = GroupChat(agents=[user_proxy, assistant], messages=[])
manager = GroupChatManager(groupchat=groupchat, llm_config=...)

user_proxy.initiate_chat(
    manager,
    message="请写一个Python函数，实现快速排序算法。"
)
```

**CrewAI**:
```python
from crewai import Agent, Task, Crew, Process
from crewai.tools import CodeInterpreterTool

# 定义Agent
coder = Agent(
    role='Senior Python Developer',
    goal='编写高质量的Python代码',
    backstory='你是有10年经验的Python专家，擅长算法实现',
    tools=[CodeInterpreterTool()],
    verbose=True
)

# 定义Task
task = Task(
    description='请写一个Python函数，实现快速排序算法。',
    agent=coder,
    expected_output='完整的Python代码，包含注释和测试用例'
)

# 执行
crew = Crew(
    agents=[coder],
    tasks=[task],
    process=Process.sequential
)
result = crew.kickoff()
```

**对比**:
- AutoGen: 对话式，user_proxy和assistant对话
- CrewAI: 任务驱动，Agent根据role和goal执行

---

### 示例2：多Agent协作（编码+审查）

**AutoGen**:
```python
# 三个Agent：产品经理、开发者、测试
pm = AssistantAgent(name="pm", ...)
dev = AssistantAgent(name="dev", ...)
qa = AssistantAgent(name="qa", ...)

groupchat = GroupChat(agents=[pm, dev, qa], ...)
manager = GroupChatManager(groupchat=groupchat)

user_proxy.initiate_chat(
    manager,
    message="我们需要实现用户登录功能，请大家讨论并完成。"
)
# 自动对话：PM提需求 → Dev说实现方案 → QA说测试用例 → Dev写代码 → QA审查
```

**CrewAI**:
```python
pm = Agent(role='产品经理', goal='定义需求', ...)
dev = Agent(role='开发者', goal='实现功能', ...)
qa = Agent(role='测试工程师', goal='确保质量', ...)

task1 = Task(description='定义登录功能需求', agent=pm)
task2 = Task(description='实现登录功能代码', agent=dev, context=[task1])
task3 = Task(description='编写测试用例', agent=qa, context=[task2])

crew = Crew(
    agents=[pm, dev, qa],
    tasks=[task1, task2, task3],
    process=Process.sequential
)
```

**对比**:
- AutoGen: 对话自动协商，更灵活但可能跑题
- CrewAI: 任务顺序依赖，流程可控但缺乏灵活性

---

## 性能与可预测性

### AutoGen的优势场景
1. **需要多轮讨论**（产品需求评审、架构设计）
2. **Human-in-the-loop**（人类随时介入）
3. **代码协作**（用户和AI结对编程）
4. **开放式探索**（问题边界不明确）

### CrewAI的优势场景
1. **流水线作业**（数据清洗 → 分析 → 报告）
2. **角色分工明确**（研究员+作家+编辑）
3. **工作流自动化**（固定流程，追求效率）
4. **需要严格输出格式**（每步输出固定结构）

---

## 选型决策树

```
你的任务是？
├── 需要多轮讨论和协商？ → AutoGen
├── 需要人类随时介入？ → AutoGen
├── 是开放式探索？ → AutoGen
│
└── 是结构化流水线？
    ├── 角色分工明确？ → CrewAI
    ├── 任务有清晰依赖？ → CrewAI
    └── 追求执行效率？ → CrewAI
```

---

## 常见问题（FAQ）

**Q1: 哪个更容易上手？**
A: CrewAI，因为role-based更符合直觉。AutoGen需要理解conversation management。

**Q2: 哪个更适合企业工作流？**
A: CrewAI，Process控制强，输出可预测。

**Q3: 哪个性能更好？**
A: 取决于场景。CrewAI在结构化任务上更快（无冗余对话）。AutoGen在复杂协作上更灵活。

**Q4: 可以混用吗？**
A: 可以。有些团队用CrewAI做任务分解，用AutoGen做讨论环节。

---

## 实测建议

1. **两个框架都试用**（各写一个demo）
2. **用你的真实业务场景测试**
3. **评估指标**：
   - 代码质量
   - 执行时间
   - 需要的调试次数
   - 是否容易跑偏

---

## 结论草稿

- 如果你需要**灵活的AI协作**，选AutoGen
- 如果你需要**可靠的工作流**，选CrewAI
- 如果**两者都想要**，考虑混合架构

---

**资料来源**:
- AutoGen官方文档: https://microsoft.github.io/autogen/
- CrewAI官方文档: https://www.crewai.com/docs/
- GitHub Issues分析（2025年最新）
- 社区讨论（Discord/Reddit）
