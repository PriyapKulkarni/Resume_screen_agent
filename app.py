import os,tempfile
from pathlib import Path
import pandas as pd
import streamlit as st
from src.parser import extract_text,get_candidate_name
from src.similarity import SemanticSimilarity
from src.ranker import rank_candidates
from src.llm_reasoner import generate_reasoning

st.set_page_config(page_title="AI Resume Screening Agent",page_icon="📄",layout="wide")
st.title("📄 AI Resume Screening Agent")
st.caption("Upload a JD and 10+ resumes. The agent parses, compares, scores and ranks candidates.")

with st.sidebar:
    st.header("Scoring")
    st.write("Skills: **40%**")
    st.write("NLP similarity: **30%**")
    st.write("Experience: **20%**")
    st.write("Education: **10%**")
    st.info("OpenAI is optional. Ranking works without it.")

jd=st.file_uploader("1. Job Description",type=["txt","pdf","docx"])
resumes=st.file_uploader("2. Resumes (10+)",type=["txt","pdf","docx"],accept_multiple_files=True)

if st.button("🚀 Screen Candidates",type="primary"):
    if not jd: st.error("Upload a Job Description."); st.stop()
    if not resumes: st.error("Upload resumes."); st.stop()
    if len(resumes)<10:st.warning(f"{len(resumes)} resumes uploaded; challenge expects 10+.")

    with tempfile.NamedTemporaryFile(delete=False,suffix=Path(jd.name).suffix) as f:
        f.write(jd.getbuffer()); jdpath=f.name
    try: jdtext=extract_text(jdpath)
    finally: os.remove(jdpath)

    candidates=[]; progress=st.progress(0)
    for i,u in enumerate(resumes):
        with tempfile.NamedTemporaryFile(delete=False,suffix=Path(u.name).suffix) as f:
            f.write(u.getbuffer()); path=f.name
        try:text=extract_text(path)
        finally:os.remove(path)
        if text.strip():candidates.append({"name":get_candidate_name(text,u.name),"file_name":u.name,"text":text})
        progress.progress((i+1)/len(resumes))

    with st.spinner("Calculating NLP similarity..."):
        sims=SemanticSimilarity().calculate_many(jdtext,candidates)
    results=rank_candidates(jdtext,candidates,sims)
    with st.spinner("Generating explanations..."):
        for r in results:r["reasoning"]=generate_reasoning(r,jdtext)

    df=pd.DataFrame(results)
    st.success(f"Screened {len(results)} candidates.")
    cols=["rank","candidate_name","overall_score","recommendation","skill_score","semantic_similarity","experience_score","education_score","experience_years"]
    st.subheader("🏆 Ranked Candidates")
    st.dataframe(df[cols],use_container_width=True,hide_index=True)

    st.subheader("🔍 Candidate Details")
    for r in results:
        with st.expander(f'#{r["rank"]} — {r["candidate_name"]} — {r["overall_score"]}/100'):
            a,b,c,d=st.columns(4)
            a.metric("Overall",f'{r["overall_score"]}/100')
            b.metric("Skills",f'{r["skill_score"]}/100')
            c.metric("NLP Similarity",f'{r["semantic_similarity"]}/100')
            d.metric("Experience",f'{r["experience_score"]}/100')
            st.write(f'**Recommendation:** {r["recommendation"]}')
            st.write(f'**Matched Skills:** {r["matched_skills"] or "None"}')
            st.write(f'**Missing Skills:** {r["missing_skills"] or "None"}')
            st.write(f'**Reasoning:** {r["reasoning"]}')

    a,b=st.columns(2)
    with a:st.download_button("Download CSV",df.to_csv(index=False),"ranked_candidates.csv","text/csv")
    with b:st.download_button("Download JSON",df.to_json(orient="records",indent=2),"ranked_candidates.json","application/json")
