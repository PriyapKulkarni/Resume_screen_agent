import os
from dotenv import load_dotenv
load_dotenv()

def fallback(c):
    strengths=[]
    if c["skill_score"]>=80: strengths.append("strong skill alignment")
    elif c["skill_score"]>=60: strengths.append("moderate skill alignment")
    if c["semantic_similarity"]>=80: strengths.append("high semantic similarity")
    elif c["semantic_similarity"]>=60: strengths.append("reasonable semantic similarity")
    if c["experience_score"]>=80: strengths.append("good experience alignment")
    if c["education_score"]>=80: strengths.append("relevant education")
    if not strengths: strengths.append("some relevant qualifications")
    s=f'{c["candidate_name"]} is a {c["recommendation"]} with an overall score of {c["overall_score"]}/100. Strengths include {", ".join(strengths)}.'
    if c["missing_skills"]: s+=f' Missing or unverified JD skills: {c["missing_skills"]}.'
    return s+" The score uses skills, semantic similarity, experience and education."

def generate_reasoning(c,jd):
    key=os.getenv("OPENAI_API_KEY","").strip()
    if not key:return fallback(c)
    try:
        from openai import OpenAI
        client=OpenAI(api_key=key)
        r=client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL","gpt-4o-mini"),temperature=.2,
            messages=[{"role":"system","content":"You are a factual recruitment screening assistant. Never invent candidate facts."},
                      {"role":"user","content":f"Analyze this candidate against the JD in 3-5 concise sentences.\nJD:\n{jd[:10000]}\nCandidate data:\n{c}"}])
        return r.choices[0].message.content.strip()
    except Exception:return fallback(c)
