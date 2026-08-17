from .skill_extractor import extract_skills,skill_match
from .scorer import experience_years,required_experience,experience_score,education_score,overall,recommendation

def rank_candidates(jd,candidates,similarities):
    jdskills=extract_skills(jd); req=required_experience(jd); out=[]
    for c,sim in zip(candidates,similarities):
        sm=skill_match(extract_skills(c["text"]),jdskills)
        yrs=experience_years(c["text"]); exp=experience_score(yrs,req); edu=education_score(c["text"],jd)
        score=overall(sm["score"],sim,exp,edu)
        out.append({"candidate_name":c["name"],"file_name":c["file_name"],"overall_score":score,
                    "recommendation":recommendation(score),"skill_score":sm["score"],
                    "semantic_similarity":sim,"experience_score":exp,"education_score":edu,
                    "experience_years":yrs,"matched_skills":", ".join(sm["matched"]),
                    "missing_skills":", ".join(sm["missing"])})
    out.sort(key=lambda x:x["overall_score"],reverse=True)
    for i,x in enumerate(out,1): x["rank"]=i
    return out
