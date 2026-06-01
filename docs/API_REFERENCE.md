# API Reference

This document provides a comprehensive overview of the classes and methods available in the AI Collaboration Framework.

## `src.core` Module

### `AgentRole` Enum

An enumeration of the different roles an agent can have.

-   `PM = "Product Manager"`
-   `ARCHITECT = "Architect"`
-   `DEVELOPER = "Developer"`
-   `QA = "QA Engineer"`
-   `SECURITY = "Security Auditor"`

### `Requirement` Class

Represents a single project requirement.

```python
@dataclass
class Requirement:
    id: str
    title: str
    description: str
    source_agent: str
    priority: str = "Medium"
    status: str = "Draft"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
```

### `DesignDecision` Class

Represents an architectural design decision.

```python
@dataclass
class DesignDecision:
    id: str
    title: str
    context: str
    decision: str
    reasoning: str
    alternatives: List[Dict[str, str]]
    consequences: Dict[str, List[str]]
    source_agent: str
    status: str = "ACCEPTED"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
```

### `Feedback` Class

Represents feedback exchanged between agents.

```python
@dataclass
class Feedback:
    id: str
    from_agent: str
    to_agent: str
    content: str
    actionable_items: List[str]
    status: str = "Pending"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
```

### `SharedContext` Class

Manages shared information between agents.

-   `__init__()`: Initializes the shared context.
-   `add_requirement(req: Requirement)`: Adds a requirement to the context.
-   `add_design_decision(decision: DesignDecision)`: Adds a design decision to the context.
-   `add_feedback(fb: Feedback)`: Adds feedback to the context.
-   `to_dict() -> Dict[str, Any]`: Returns the context as a dictionary.
-   `export_json() -> str`: Exports the context as a JSON string.

### `QAValidator` Class

Provides methods for validating different stages of development.

-   `__init__(context: SharedContext)`: Initializes the validator with a shared context.
-   `validate_prd(prd: Dict[str, Any]) -> Dict[str, Any]`: Validates a Product Requirement Document.
-   `validate_architecture(architecture: Dict[str, Any]) -> Dict[str, Any]`: Validates an architectural design.
-   `validate_implementation(code: str, component_name: str) -> Dict[str, Any]`: Validates code implementation.

### `KnowledgeBase` Class

Manages design patterns, templates, and project history.

-   `__init__()`: Initializes the knowledge base.
-   `add_pattern(name: str, description: str, example: str)`: Adds a design pattern.
-   `suggest_patterns(requirement: str) -> List[Dict[str, Any]]`: Suggests patterns based on a requirement.

### `ADRSystem` Class

Manages Architecture Decision Records.

-   `__init__(context: SharedContext)`: Initializes the ADR system.
-   `record_decision(decision: DesignDecision)`: Records a design decision.
-   `get_decisions() -> List[DesignDecision]`: Retrieves all recorded decisions.

### `FeedbackLoop` Class

Manages feedback exchange.

-   `__init__(context: SharedContext)`: Initializes the feedback loop.
-   `submit_feedback(feedback: Feedback)`: Submits new feedback.
-   `get_pending_feedback(agent_name: str) -> List[Feedback]`: Retrieves pending feedback for a specific agent.

### `WorkflowType` Enum

An enumeration of different workflow types.

-   `STANDARD = "Standard"`
-   `FAST_TRACK = "Fast Track"`
-   `SECURITY_CRITICAL = "Security Critical"`

### `AdaptiveWorkflow` Class

Selects and manages workflows based on project characteristics.

-   `__init__(context: SharedContext)`: Initializes the adaptive workflow system.
-   `select_workflow(project_complexity: int, security_sensitive: bool = False) -> WorkflowType`: Selects a workflow type.
-   `get_stages(workflow_type: WorkflowType) -> List[str]`: Returns the stages for a given workflow type.

## `src.agents` Module

### `BaseAgent` Abstract Class

Base class for all agents.

-   `__init__(role: AgentRole, context: SharedContext)`: Initializes the agent with a role and shared context.
-   `execute_task(task_description: str) -> Any`: Abstract method to be implemented by subclasses.

### `PMAgent` Class

Product Manager Agent.

-   `__init__(context: SharedContext)`: Initializes the PM agent.
-   `define_requirement(title: str, description: str, priority: str = "Medium") -> Requirement`: Defines a new requirement.
-   `execute_task(task_description: str)`: Processes PM-specific tasks.

### `ArchitectAgent` Class

Architect Agent.

-   `__init__(context: SharedContext)`: Initializes the Architect agent.
-   `make_decision(title: str, context: str, decision: str, reasoning: str) -> DesignDecision`: Records a design decision.
-   `execute_task(task_description: str)`: Processes Architect-specific tasks.

### `DeveloperAgent` Class

Developer Agent.

-   `__init__(context: SharedContext)`: Initializes the Developer agent.
-   `implement_feature(requirement_id: str) -> str`: Simulates feature implementation.
-   `execute_task(task_description: str)`: Processes Developer-specific tasks.

### `QAAgent` Class

QA Engineer Agent.

-   `__init__(context: SharedContext)`: Initializes the QA agent.
-   `run_validation(component: str, code: str)`: Runs validation on a component.
-   `execute_task(task_description: str)`: Processes QA-specific tasks.

### `CollaborationOrchestrator` Class

Orchestrates the collaboration between different agents.

-   `__init__()`: Initializes the orchestrator and agents.
-   `run_workflow(project_name: str, requirements_list: List[Dict[str, str]])`: Runs a complete project workflow.
