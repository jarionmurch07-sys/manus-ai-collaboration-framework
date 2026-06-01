import json
from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import List, Dict, Any, Optional
from datetime import datetime

class AgentRole(Enum):
    PM = "Product Manager"
    ARCHITECT = "Architect"
    DEVELOPER = "Developer"
    QA = "QA Engineer"
    SECURITY = "Security Auditor"

@dataclass
class Requirement:
    id: str
    title: str
    description: str
    source_agent: str
    priority: str = "Medium"
    status: str = "Draft"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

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

@dataclass
class Feedback:
    id: str
    from_agent: str
    to_agent: str
    content: str
    actionable_items: List[str]
    status: str = "Pending"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

class SharedContext:
    def __init__(self):
        self.requirements: List[Requirement] = []
        self.design_decisions: List[DesignDecision] = []
        self.risks: List[Dict[str, Any]] = []
        self.assumptions: List[Dict[str, Any]] = []
        self.feedback_history: List[Feedback] = []
        self.metadata: Dict[str, Any] = {}

    def add_requirement(self, req: Requirement):
        self.requirements.append(req)

    def add_design_decision(self, decision: DesignDecision):
        self.design_decisions.append(decision)

    def add_feedback(self, fb: Feedback):
        self.feedback_history.append(fb)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "requirements": [asdict(r) for r in self.requirements],
            "design_decisions": [asdict(d) for d in self.design_decisions],
            "risks": self.risks,
            "assumptions": self.assumptions,
            "feedback_history": [asdict(f) for f in self.feedback_history],
            "metadata": self.metadata
        }

    def export_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2)

class QAValidator:
    def __init__(self, context: SharedContext):
        self.context = context

    def validate_prd(self, prd: Dict[str, Any]) -> Dict[str, Any]:
        issues = []
        if not prd.get("title"): issues.append("Missing title")
        if not prd.get("requirements"): issues.append("No requirements defined")
        return {"valid": len(issues) == 0, "issues": issues}

    def validate_architecture(self, architecture: Dict[str, Any]) -> Dict[str, Any]:
        issues = []
        if not architecture.get("components"): issues.append("Missing components")
        # Cross-reference with requirements
        req_ids = {r.id for r in self.context.requirements}
        covered_reqs = set(architecture.get("covered_requirements", []))
        missing = req_ids - covered_reqs
        if missing: issues.append(f"Requirements not addressed: {missing}")
        return {"valid": len(issues) == 0, "issues": issues}

    def validate_implementation(self, code: str, component_name: str) -> Dict[str, Any]:
        # Placeholder for static analysis or LLM-based code review
        return {"valid": True, "issues": [], "component": component_name}

class KnowledgeBase:
    def __init__(self):
        self.patterns: List[Dict[str, Any]] = []
        self.templates: Dict[str, str] = {}
        self.history: List[Dict[str, Any]] = []

    def add_pattern(self, name: str, description: str, example: str):
        self.patterns.append({"name": name, "description": description, "example": example})

    def suggest_patterns(self, requirement: str) -> List[Dict[str, Any]]:
        # Simple keyword matching for demonstration
        return [p for p in self.patterns if any(word in requirement.lower() for word in p['name'].lower().split())]

class ADRSystem:
    def __init__(self, context: SharedContext):
        self.context = context

    def record_decision(self, decision: DesignDecision):
        self.context.add_design_decision(decision)

    def get_decisions(self) -> List[DesignDecision]:
        return self.context.design_decisions

class FeedbackLoop:
    def __init__(self, context: SharedContext):
        self.context = context

    def submit_feedback(self, feedback: Feedback):
        self.context.add_feedback(feedback)

    def get_pending_feedback(self, agent_name: str) -> List[Feedback]:
        return [f for f in self.context.feedback_history if f.to_agent == agent_name and f.status == "Pending"]

class WorkflowType(Enum):
    STANDARD = "Standard"
    FAST_TRACK = "Fast Track"
    SECURITY_CRITICAL = "Security Critical"

class AdaptiveWorkflow:
    def __init__(self, context: SharedContext):
        self.context = context

    def select_workflow(self, project_complexity: int, security_sensitive: bool = False) -> WorkflowType:
        if security_sensitive:
            return WorkflowType.SECURITY_CRITICAL
        if project_complexity < 3:
            return WorkflowType.FAST_TRACK
        return WorkflowType.STANDARD

    def get_stages(self, workflow_type: WorkflowType) -> List[str]:
        stages = {
            WorkflowType.STANDARD: ["PM", "Architect", "Developer", "QA"],
            WorkflowType.FAST_TRACK: ["PM", "Developer", "QA"],
            WorkflowType.SECURITY_CRITICAL: ["PM", "Security", "Architect", "Developer", "Security", "QA"]
        }
        return stages.get(workflow_type, stages[WorkflowType.STANDARD])
