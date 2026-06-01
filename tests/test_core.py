import pytest
from src.core import SharedContext, Requirement, DesignDecision, Feedback, QAValidator

def test_shared_context():
    context = SharedContext()
    req = Requirement(id="REQ-001", title="Test Req", description="Desc", source_agent="PM")
    context.add_requirement(req)
    assert len(context.requirements) == 1
    assert context.requirements[0].id == "REQ-001"

    decision = DesignDecision(
        id="ADR-001", title="Test ADR", context="Ctx", decision="Dec", 
        reasoning="Res", alternatives=[], consequences={}, source_agent="Architect"
    )
    context.add_design_decision(decision)
    assert len(context.design_decisions) == 1

def test_qa_validator():
    context = SharedContext()
    validator = QAValidator(context)
    
    # Test PRD validation
    prd = {"title": "Test PRD", "requirements": ["Req 1"]}
    result = validator.validate_prd(prd)
    assert result["valid"] is True

    # Test Architecture validation
    arch = {"components": ["Comp 1"], "covered_requirements": ["REQ-001"]}
    req = Requirement(id="REQ-001", title="Test Req", description="Desc", source_agent="PM")
    context.add_requirement(req)
    result = validator.validate_architecture(arch)
    assert result["valid"] is True
