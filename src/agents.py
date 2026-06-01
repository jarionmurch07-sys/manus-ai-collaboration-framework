from typing import List, Dict, Any, Optional
from abc import ABC, abstractmethod
from .core import SharedContext, AgentRole, Requirement, DesignDecision, Feedback, QAValidator

class BaseAgent(ABC):
    def __init__(self, role: AgentRole, context: SharedContext):
        self.role = role
        self.context = context

    @abstractmethod
    def execute_task(self, task_description: str) -> Any:
        pass

class PMAgent(BaseAgent):
    def __init__(self, context: SharedContext):
        super().__init__(AgentRole.PM, context)

    def define_requirement(self, title: str, description: str, priority: str = "Medium") -> Requirement:
        req_id = f"REQ-{len(self.context.requirements) + 1:03d}"
        req = Requirement(id=req_id, title=title, description=description, source_agent=self.role.value, priority=priority)
        self.context.add_requirement(req)
        return req

    def execute_task(self, task_description: str):
        # Logic to process PM tasks
        return f"PM processed: {task_description}"

class ArchitectAgent(BaseAgent):
    def __init__(self, context: SharedContext):
        super().__init__(AgentRole.ARCHITECT, context)

    def make_decision(self, title: str, context: str, decision: str, reasoning: str) -> DesignDecision:
        dec_id = f"ADR-{len(self.context.design_decisions) + 1:03d}"
        adr = DesignDecision(
            id=dec_id, title=title, context=context, decision=decision, 
            reasoning=reasoning, alternatives=[], consequences={}, source_agent=self.role.value
        )
        self.context.add_design_decision(adr)
        return adr

    def execute_task(self, task_description: str):
        return f"Architect processed: {task_description}"

class DeveloperAgent(BaseAgent):
    def __init__(self, context: SharedContext):
        super().__init__(AgentRole.DEVELOPER, context)

    def implement_feature(self, requirement_id: str) -> str:
        # Implementation logic
        return f"Implementation for {requirement_id}"

    def execute_task(self, task_description: str):
        return f"Developer processed: {task_description}"

class QAAgent(BaseAgent):
    def __init__(self, context: SharedContext):
        super().__init__(AgentRole.QA, context)
        self.validator = QAValidator(context)

    def run_validation(self, component: str, code: str):
        return self.validator.validate_implementation(code, component)

    def execute_task(self, task_description: str):
        return f"QA processed: {task_description}"

class CollaborationOrchestrator:
    def __init__(self):
        self.context = SharedContext()
        self.pm = PMAgent(self.context)
        self.architect = ArchitectAgent(self.context)
        self.developer = DeveloperAgent(self.context)
        self.qa = QAAgent(self.context)

    def run_workflow(self, project_name: str, requirements_list: List[Dict[str, str]]):
        print(f"--- Starting Project: {project_name} ---")
        
        # 1. PM Phase
        for req_data in requirements_list:
            req = self.pm.define_requirement(req_data['title'], req_data['description'])
            print(f"[PM] Created {req.id}: {req.title}")

        # 2. Architect Phase
        decision = self.architect.make_decision(
            "System Architecture", 
            "Initial design", 
            "Microservices", 
            "Scalability needs"
        )
        print(f"[Architect] Made Decision: {decision.title}")

        # 3. Developer Phase
        for req in self.context.requirements:
            code = self.developer.implement_feature(req.id)
            print(f"[Developer] Implemented {req.id}")

            # 4. QA Phase
            result = self.qa.run_validation(req.id, code)
            print(f"[QA] Validated {req.id}: {result['valid']}")

        print(f"--- Project {project_name} Completed ---")
        return self.context.export_json()
