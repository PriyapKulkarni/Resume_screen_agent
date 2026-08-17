import argparse,json
from pathlib import Path
import pandas as pd
from .parser import extract_text,get_candidate_name
from .similarity import SemanticSimilarity
from .ranker import rank_candidates
from .llm_reasoner import generate_reasoning

def load_candidates(folder):
    out=[]
    for f in sorted(Path(folder).iterdir()):
        if f.suffix.lower() not in {".pdf",".docx",".txt"}:continue
        try:
            text=extract_text(str(f))
            if text.strip():out.append({"name":get_candidate_name(text,f.name),"file_name":f.name,"text":text})
        except Exception as e: print(f"Warning: {f.name}: {e}")
    return out

def run(jd_path,resume_dir,output="output"):
    jd=Path(jd_path).read_text(encoding="utf-8")
    candidates=load_candidates(resume_dir)
    if not candidates:raise RuntimeError("No readable resumes found.")
    print(f"Loaded {len(candidates)} resumes.")
    if len(candidates)<10:print("WARNING: challenge expects 10+ resumes.")
    print("Loading NLP model...")
    sims=SemanticSimilarity().calculate_many(jd,candidates)
    results=rank_candidates(jd,candidates,sims)
    print("Generating explanations...")
    for r in results:r["reasoning"]=generate_reasoning(r,jd)
    Path(output).mkdir(exist_ok=True)
    pd.DataFrame(results).to_csv(Path(output)/"ranked_candidates.csv",index=False)
    (Path(output)/"ranked_candidates.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
    print("\nRANKING")
    for r in results:print(f'{r["rank"]:>2}. {r["candidate_name"]:<25} {r["overall_score"]:>6.2f}  {r["recommendation"]}')
    print(f"\nSaved to {output}/")
    return results

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--jd",default="data/job_description.txt")
    p.add_argument("--resumes",default="data/resumes")
    p.add_argument("--output",default="output")
    a=p.parse_args()
    run(a.jd,a.resumes,a.output)
