"""
AI Collaboration Framework

A production-grade framework for multi-agent AI collaboration.
"""

__version__ = "1.0.0"
__author__ = "AI Collaboration Framework Team"

from .core import (
    SharedContext,
    QAValidator,
    KnowledgeBase,
    ADRSystem,
    FeedbackLoop,
    AdaptiveWorkflow,
    AgentRole,
    Requirement,
    DesignDecision,
    Feedback,
    WorkflowType
)

from .agents import (
    BaseAgent,
    PMAgent,
    ArchitectAgent,
    DeveloperAgent,
    QAAgent,
    CollaborationOrchestrator
)

__all__ = [
    "SharedContext",
    "QAValidator",
    "KnowledgeBase",
    "ADRSystem",
    "FeedbackLoop",
    "AdaptiveWorkflow",
    "AgentRole",
    "Requirement",
    "DesignDecision",
    "Feedback",
    "WorkflowType",
    "BaseAgent",
    "PMAgent",
    "ArchitectAgent",
    "DeveloperAgent",
    "QAAgent",
    "CollaborationOrchestrator"
]
