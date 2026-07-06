# Multi-Agent Enterprise System

Enterprise-grade multi-agent architecture built using LangGraph featuring Research, Analysis, Reporting and Review agents with shared memory, task delegation, workflow analytics and an interactive Streamlit dashboard.

---

## Features

- Research Agent
- Analyst Agent
- Reporting Agent
- Review Agent
- Shared Memory
- Agent Communication
- Task Delegation
- LangGraph Orchestration
- Streamlit Enterprise Dashboard
- Workflow Analytics
- Interactive Charts
- Validation Pipeline
- Report Downloads
- Memory Explorer

---

## Architecture

```text
User Query
     │
     ▼

Research Agent
     │
     ▼

Shared Memory
(EnterpriseState)

     │
     ▼

Analyst Agent
     │
     ▼

Shared Memory

     │
     ▼

Reporting Agent
     │
     ▼

Shared Memory

     │
     ▼

Review Agent
     │
     ▼

Final Approved Report
```

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | LangGraph |
| UI | Streamlit |
| Charts | Plotly |
| State Management | EnterpriseState |
| Language | Python |
| Visualization | Plotly + Matplotlib |
| Memory | Shared Memory |
| Validation | Review Agent |

---

## Agents

### Research Agent
Responsible for collecting information.

### Analyst Agent
Responsible for analyzing collected information.

### Reporting Agent
Responsible for generating structured reports.

### Review Agent
Responsible for validating generated reports.

---

## Shared Memory

```python
class EnterpriseState(TypedDict):

    query:str

    research:str

    analysis:str

    report:str

    review:dict

    workflow_id:str

    created_at:str
```

---

## Dashboard Features

### Executive Analytics

- KPI Cards
- Quality Gauge
- Agent Completion Analytics
- Capability Radar
- Workflow Timeline
- Communication Matrix
- Workflow Graph

### Operations

- Research Workspace
- Analysis Workspace
- Reporting Workspace
- Review Workspace
- Shared Memory Viewer
- Logs Explorer
- Execution Table
- Metadata Explorer

---

## Installation

```bash
git clone https://github.com/ajomina/multi-agent-enterprise-system.git

cd multi-agent-enterprise-system

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

---

## Run Dashboard

```bash
streamlit run dashboard/app.py
```

---

## Run CLI

```bash
python main.py
```

---

## Sample Query

```text
Market analysis for electric vehicles
```

---

## Deliverables

- Architecture
- Demo
- Shared Memory
- Agent Communication
- Task Delegation
- Enterprise Dashboard

---