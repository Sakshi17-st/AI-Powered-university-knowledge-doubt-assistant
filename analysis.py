"""Run: python -m app.analysis.analysis"""
import json, collections
from app.core.config import PROCESSED_DATA
def analyse():
 rows=[json.loads(x) for x in PROCESSED_DATA.read_text(encoding='utf-8').splitlines()]
 sizes=[len(x['text']) for x in rows]; subjects=collections.Counter(x['metadata']['subject'] for x in rows)
 report={"chunks":len(rows),"documents":len(set(x['metadata']['filename'] for x in rows)),"average_chunk_size":round(sum(sizes)/len(sizes),2) if sizes else 0,"min_chunk_size":min(sizes,default=0),"max_chunk_size":max(sizes,default=0),"duplicate_chunks":len(rows)-len(set(x['text'] for x in rows)),"subject_distribution":subjects,"notes":"Semantic retrieval plus an LLM is preferred over classical classification because questions are open-ended and grounded in changing documents."}
 print(json.dumps(report,indent=2,default=dict)); return report
if __name__=='__main__': analyse()
