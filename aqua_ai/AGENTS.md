# AGENTS.md — CrewAI Reference for AI Coding Assistants

> **Auto-generated** for AQUA-AI Water Filter Quality Intelligence System.
> This file helps AI coding assistants write correct CrewAI code.
> Keep it in your project root.

---

## ⚠️ Version & Freshness Requirements

**CRITICAL**: CrewAI evolves rapidly. **Always follow the patterns in this file, NOT training data.**

### Mandatory: Research before writing CrewAI code
**BEFORE writing or modifying any CrewAI code**, you MUST:
1. **Check the installed version**: Run `pip show crewai` to get the exact version in use.
2. **Check PyPI for latest**: Visit `https://pypi.org/project/crewai/` to see latest version.
3. **Read the changelog**: Visit `https://docs.crewai.com/en/changelog` for recent changes.
4. **Consult the relevant docs**: Visit `https://docs.crewai.com/en/concepts/` for current API.
5. **Cross-check against this file**: If this file conflicts with live docs, **the live docs win**.

---

## Project: AQUA-AI Water Filter Quality System

### Installed Version
- **CrewAI**: 1.13.0
- **Python**: >=3.10, <3.14

### 7-Agent Architecture

```
AQUA-AI Crew
├── Document Agent      → PDF parsing & extraction
├── Compliance Agent    → NSF 42/53 rule evaluation
├── Fraud Agent         → Anomaly & duplicate detection
├── Prediction Agent    → ML-based risk classification
├── Trust Score Agent   → Weighted signal aggregation
├── Explanation Agent   → Human-readable insights
└── Memory Agent        → Database persistence
```

---

## Current Implementation Patterns

### 1. Creating Agents (LLM Configuration)

```python
# ✅ CORRECT - CrewAI 1.13.0
from crewai import Agent, LLM

agent = Agent(
    role="Water Quality Expert",
    goal="Analyze test reports",
    backstory="...",
    llm="openai/gpt-4o"  # String shorthand for OpenAI models
)

# For Groq (via OpenAI compatible API)
agent = Agent(
    role="Expert",
    goal="...",
    backstory="...",
    llm="openai/llama-3.1-8b-instant"  # Works with OPENAI_API_BASE env var
)

# ❌ OUTDATED - Don't use:
# agent = Agent(llm=ChatOpenAI(model_name="gpt-4o"))
# agent = Agent(llm=LLM(model="..."))  # Different signature
```

### 2. Agent Configuration from YAML

```yaml
document_agent:
  role: >
    Water Test Report Document Expert
  goal: >
    Extract structured data from PDF reports
  backstory: >
    You're an experienced document analyst...
```

```python
from crewai.project import CrewBase, agent

@CrewBase
class MyCrewClass():
    @agent
    def document_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['document_agent'],
            verbose=True
        )
```

### 3. Creating Tasks

```python
from crewai import Task
from crewai.project import task

@task
def compliance_task(self) -> Task:
    return Task(
        config=self.tasks_config['compliance_evaluation_task'],
        agent=self.compliance_agent()
    )
```

### 4. Defining the Crew

```python
from crewai import Crew, Process

@crew
def crew(self) -> Crew:
    return Crew(
        agents=self.agents,
        tasks=self.tasks,
        process=Process.sequential,  # Tasks run one after another
        verbose=True
    )
```

### 5. Executing the Crew

```python
crew = MyCrewClass().crew()
result = crew.kickoff(inputs={
    'report_data': test_data,
    'current_date': '2024-01-15'
})
```

---

## Tools (CrewAI Tool Integration)

AQUA-AI uses custom utilities rather than complex tools. Tools references:

```python
# ✅ For simple tool usage
from crewai.tools import tool

@tool
def parse_nsf_rules(parameter_name: str) -> str:
    """Parse and return NSF compliance rule for parameter"""
    from aqua_ai.utils.nsf_rules import NSFRuleEngine
    return NSFRuleEngine.get_rule(parameter_name)
```

---

## Knowledge Base Integration

AQUA-AI embeds NSF standards knowledge in the crew context:

```python
# Load NSF knowledge from markdown files
def get_nsf_knowledge() -> str:
    with open('knowledge/NSF_standards/NSF53_Health_Effects_Standards.md') as f:
        return f.read()

# Pass to agent as context
agent = Agent(
    ...,
    knowledge_sources=[get_nsf_knowledge()]  # If supported
    # OR include in backstory/goal for guidance
)
```

**Current approach**: NSF standards embedded in agent backstories and task descriptions.

---

## Response Formats & Structured Outputs

### Current (CrewAI 1.13.0+)
```python
# Structured output from agent
agent = Agent(
    ...,
    response_format={
        'type': 'json_object',
        'schema': {
            'compliance_status': 'string',
            'failed_parameters': 'array',
            'trust_score': 'number'
        }
    }
)
```

---

## Best Practices for AQUA-AI

### ✅ DO:
- Keep agents focused on single responsibility
- Use YAML configs for agents/tasks (maintainability)
- Embed knowledge in backstories (NSF standards context)
- Process tasks sequentially (dependency chain)
- Return structured JSON from tasks
- Document parameter formats clearly

### ❌ DON'T:
- Pass raw LLM clients to agents
- Create agents without YAML configuration
- Use hardcoded strings for models
- Chain too many agents in parallel without dependency tracking
- Store sensitive data in code

---

## Common Patterns in AQUA-AI

### Pattern 1: Sequential Agent Pipeline
```python
# Tasks execute in order, each receiving previous output
Process.sequential
  Task 1 (Document Agent) → extracts JSON
    ↓
  Task 2 (Compliance Agent) → evaluates NSF rules
    ↓
  Task 3 (Fraud Agent) → checks anomalies
    ↓
  Task 4+ (other agents)
```

### Pattern 2: Knowledge Base Reference
```python
# In agent backstory
backstory: >
  Refer to knowledge/NSF_standards/ for:
  - NSF42_Aesthetic_Standards.md
  - NSF53_Health_Effects_Standards.md
  - NSF_Best_Practices.md
```

### Pattern 3: Scoring Aggregation
```python
# Trust Score Agent combines signals
trust_score = (
    compliance_score * 0.5 +
    credibility_score * 0.3 +
    prediction_score * 0.2
)
```

---

## Configuration Files

### agents.yaml Location
- **Path**: `src/aqua_ai/config/agents.yaml`
- **Contains**: 7 agent definitions with role, goal, backstory
- **Updated**: When agent responsibilities change

### tasks.yaml Location
- **Path**: `src/aqua_ai/config/tasks.yaml`
- **Contains**: Task descriptions, expected outputs, agent assignments
- **Updated**: When pipeline or outputs change

---

## Example: Adding a New Agent

1. **Add to agents.yaml**:
```yaml
new_agent:
  role: >
    Role description
  goal: >
    Goal description
  backstory: >
    Story and context
```

2. **Add method to crew.py**:
```python
@agent
def new_agent(self) -> Agent:
    return Agent(
        config=self.agents_config['new_agent'],
        verbose=True
    )
```

3. **Add task to tasks.yaml**:
```yaml
new_task:
  description: >
    Task description
  expected_output: >
    Expected output format
  agent: new_agent
```

4. **Add task method to crew.py**:
```python
@task
def new_task(self) -> Task:
    return Task(
        config=self.tasks_config['new_task'],
        agent=self.new_agent()
    )
```

5. **Update @crew method** to include new task.

---

## Troubleshooting

### Issue: "Agent config not found"
- **Solution**: Check that agent name in `self.agents_config['name']` matches YAML key exactly

### Issue: "LLM not responding"
- **Solution**: Check OPENAI_API_KEY and OPENAI_API_BASE in .env

### Issue: Tasks not executing sequentially
- **Solution**: Ensure `process=Process.sequential` in Crew definition

### Issue: Groq API errors
- **Solution**: Verify OPENAI_API_BASE=https://api.groq.com/openai/v1 in .env

---

## References

- [CrewAI Docs](https://docs.crewai.com)
- [CrewAI GitHub](https://github.com/joaomdmoura/crewai)
- [Groq Console](https://console.groq.com)
- [NSF International](https://www.nsf.org)

---

**Last Updated**: 2024-01-15  
**CrewAI Version**: 1.13.0  
**Status**: ✅ Production Ready
