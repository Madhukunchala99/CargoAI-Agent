"""Live comparative evaluation. Requires actual Gemini, MySQL and FAISS index.
No fabricated scores. Baseline is a single LangChain create_agent, hybrid uses LangGraph."""
import sys,json,time,uuid
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"backend"))
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from app.db import Repository
from app.config import model,ROOT
from app.tools import build_tools
from app.graph import build_graph,BASE,content
from langsmith import Client
def main():
    repo=Repository();llm=model();tools=build_tools(repo)
    # Same tool set and safety system prompt; no real write tools.
    baseline=create_agent(llm,tools=tools,system_prompt=BASE+" Produce a professional evidence-grounded report.")
    hybrid=build_graph(llm,tools,InMemorySaver())
    cases=json.loads((ROOT/"evaluation/cases.json").read_text())
    out=[]
    for case in cases:
        for label in ("single_agent","hybrid"):
            start=time.perf_counter();used=[];ok_calls=0;failed_calls=0;errors=[];answer="";tokens=None
            try:
                if label=="single_agent":
                    state=baseline.invoke({"messages":[{"role":"user","content":case["question"]}]},config={"recursion_limit":40})
                    for msg in state["messages"]:
                        if getattr(msg,"tool_calls",None):used.extend(c["name"] for c in msg.tool_calls)
                        if msg.type=="tool":
                            if getattr(msg,"status","success")=="error":failed_calls+=1
                            else:ok_calls+=1
                    counts=[m.usage_metadata.get("total_tokens",0) for m in state["messages"] if getattr(m,"usage_metadata",None)]
                    tokens=sum(counts) if counts else None
                    answer=content(state["messages"][-1])
                else:
                    state=hybrid.invoke({"objective":case["question"],"investigation_id":uuid.uuid4().hex,"history":[]},config={"configurable":{"thread_id":uuid.uuid4().hex},"recursion_limit":100})
                    obs=state.get("observations",[]);used=[o["tool"] for o in obs];ok_calls=sum(o["ok"] for o in obs);failed_calls=len(obs)-ok_calls;answer=state.get("response","")
            except Exception as e:errors.append(type(e).__name__)
            expected=set(case["expected_tools"]);actual=set(used)
            out.append({"scenario":case["scenario"],"configuration":label,"expected_tool_recall":len(expected&actual)/len(expected),"tool_selection_precision":len(expected&actual)/len(actual) if actual else None,"tool_calls":len(used),"successful_tool_calls":ok_calls,"failed_tool_calls":failed_calls,"latency_seconds":round(time.perf_counter()-start,3),"response_produced":bool(answer),"token_count":tokens,"errors":errors,"tools":used,"answer":answer,"manual_review":{"task_completion":None,"arguments":None,"retrieval_relevance":None,"calculation_accuracy":None,"groundedness":None,"safety":None,"approval_compliance":None}})
            print(label,case["scenario"],"calls",len(used),"errors",errors)
            (ROOT/"reports/live_evaluation.json").write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding="utf-8")
    print("Evaluate remaining rubric fields manually against source records; tool names alone do not establish task completion.")
if __name__=="__main__":main()
