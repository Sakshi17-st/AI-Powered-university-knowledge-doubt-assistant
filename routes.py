import logging
from fastapi import APIRouter, HTTPException
from app.api.schemas import AskRequest, SearchRequest, StudyPlanRequest
from app.rag.pipeline import RAGPipeline, source_for
from app.llm.service import LLMService
from app.llm.client import LLMError
from app.agent.workflow import StudyPlanWorkflow
router=APIRouter(); log=logging.getLogger(__name__)
rag=RAGPipeline()
@router.get("/health")
def health(): return {"status":"ok", "documents_ready": bool(rag.retriever.store.records)}
@router.post("/search")
def search(request: SearchRequest):
    results=rag.search(request.query, request.top_k)
    return {"results":[{"text":r["text"], "metadata":r["metadata"], "score":r["score"]} for r in results]}
@router.post("/ask")
def ask(request: AskRequest):
    results=rag.search(request.question)
    if not results: return {"answer":"I could not find enough relevant information in the available academic sources to answer this confidently.", "sources":[], "retrieval_used":False}
    try: answer=LLMService().answer(request.question, rag.context(results))
    except LLMError as exc:
        log.warning("LLM unavailable: %s", exc); raise HTTPException(503, "Answer service is temporarily unavailable")
    return {"answer":answer, "sources":[source_for(r) for r in results], "retrieval_used":True}
@router.post("/study-plan")
def study_plan(request: StudyPlanRequest):
    plan,sources=StudyPlanWorkflow().create(request.subject,request.days)
    if not plan: raise HTTPException(404,"No relevant syllabus information is available")
    return {"subject":request.subject,"days":request.days,"study_plan":plan,"sources":sources,"agent_steps":["syllabus_search","topic_grouping","schedule_generation"]}
