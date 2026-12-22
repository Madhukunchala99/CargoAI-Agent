"""Scripted model solely for deterministic tests, never loaded by production app."""
from app.graph import Route,Report,Finding
from langchain_core.messages import AIMessage
import json
class Runner:
    def __init__(self,call):self.call=call
    def invoke(self,msgs):return self.call(msgs)
class TestModel:
    def __init__(self,intent="investigation",batches=None,approval=False):
        self.intent=intent;self.batches=batches or [];self.i=0;self.approval=approval;self.inputs=[]
    def with_structured_output(self,schema):
        def f(msgs):
            self.inputs.append(msgs)
            if schema==Route:return Route(intent=self.intent,simulated_approval=self.approval)
            payload=json.loads(msgs[-1].content);refs=payload["allowed_evidence"]
            return Report(title="Test investigation",executive_summary="Test-only report.",observations=[Finding(heading="Test observation",detail="Retrieved fixture records",evidence=refs[:1]+["FABRICATED-ID"])],risk_level="Unknown")
        return Runner(f)
    def bind_tools(self,tools):
        def f(msgs):
            self.inputs.append(msgs)
            batch=self.batches[self.i] if self.i<len(self.batches) else [];self.i+=1
            return AIMessage(content="",tool_calls=[{"name":n,"args":a,"id":f"call-{self.i}-{j}","type":"tool_call"} for j,(n,a) in enumerate(batch)])
        return Runner(f)
    def invoke(self,msgs):self.inputs.append(msgs);return AIMessage(content="Test general answer.")
