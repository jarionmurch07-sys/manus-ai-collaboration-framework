import pytest
from src.agents import CollaborationOrchestrator, PMAgent, ArchitectAgent, DeveloperAgent, QAAgent
from src.core import SharedContext

def test_orchestrator():
    orchestrator = CollaborationOrchestrator()
    requirements = [{"title": "Test Req", "description": "Test Desc"}]
    result = orchestrator.run_workflow("Test Project", requirements)
    assert "requirements" in result
    assert "Test Req" in result

def test_pm_agent():
    context = SharedContext()
    pm = PMAgent(context)
    req = pm.define_requirement("Title", "Desc")
    assert req.id == "REQ-001"
    assert len(context.requirements) == 1
