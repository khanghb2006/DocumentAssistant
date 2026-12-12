"""
    Measure retrieval and answer uality on the questions in eval/questions.json 
    
    Usage : 
        python -m eval.run_eval     # full run , calls the LLM
        python -m eval.run_eval --no-llm    # retrieval only, free
"""

import json
import re
import sys
import time
from pathlib import Path

from app.generator import  NOT_FOUND , answer
from app.retriever import search

QUESTIONS_FILE = Path("eval/questions.json")
K_VALUES = (3 , 8)
ANSWER_K = 8 # number of chunks the chatbot sends to the LLM

# Matches "[file , trang N]"
CITATION = re.compile(r"[\[;]\s*([^\[\];,]+),\s*trang\s*(\d+)")

# A source is identified by (file name , 0-based page)
Source = tuple[str , int]

def load_cases() -> list[dict]:
    return json.loads(QUESTIONS_FILE.read_text(encoding="utf-8"))

def expected_sources(case : dict) -> set[Source]:
    return {(s["file"], s["page"]) for s in case["sources"]}

def retrieved_sources(question : str , k : int) -> set[Source]:
    return {(Path(docs.metadata["source"]).name , docs.metadata.get("page" , 0))
                for docs , _ in search(question , k)}
    

def cited_sources(reply : str) -> set[Source]:
    # The bot show 1-based pages, metadata is 0-based
    return {(file.strip() , int(page) - 1) 
            for file , page in CITATION.findall(reply)}
    
def evaluate_retrieval(cases : list[dict] , k : int) -> None:
    # Out-of-scope cases have no source to find
    cases = [c for c in cases if c["sources"]]
    
    misses = [c["id"] for c in cases
              if not expected_sources(c) <= retrieved_sources(c["question"] , k)]
    
    print(f"Hit rate@{k} : {len(cases) - len(misses)}/{len(cases)} missed ids : {misses}")
    

def evaluate_answers(cases : list[dict]) -> None:
    correct_refusals, false_refusals, valid_citations = [] , [] , []
    errors = []
    
    for case in cases:
        time.sleep(5)
        try:
            reply = "".join(answer(case["question"] , ANSWER_K)).strip()
            
        except Exception as e:
            errors.append(case["id"])
            print(f"{case["id"]:> 2} ERROR {e}")
            continue
        
        refused = reply.startswith(NOT_FOUND)
        
        if not case["sources"]:
            correct_refusals.append(refused)
        else:
            false_refusals.append(refused)
            
            if not refused:
                cited = cited_sources(reply)
                
                valid_citations.append(bool(cited) and cited <= 
                        retrieved_sources(case["question"] , ANSWER_K))
                
        if "--show" in sys.argv:
            print(reply)
            
        print(f"{case['id']:>2} {"REFUSED" if refused else "ANSWERED"}")
            
    
    print(f"\nCorrect refusals: {sum(correct_refusals)}/{len(correct_refusals)}")
    print(f"False refusals:   {sum(false_refusals)}/{len(false_refusals)}")
    print(f"Valid citations:  {sum(valid_citations)}/{len(valid_citations)}")
    if errors:
        print(f"Skipped because of errors: {errors}")
        
        
def main() -> None:
    cases = load_cases()
    
    # Optional ids on the command line run only those cases
    ids = {int(a) for a in sys.argv[1:] if a.isdigit()}
    
    if ids :
        cases = [c for c in cases if c["id"] in ids]
    
    for k in K_VALUES:
        evaluate_retrieval(cases , k)
    
    if "--no-llm" not in sys.argv:
        print()
        evaluate_answers(cases)
        
if __name__ == "__main__":
    main()