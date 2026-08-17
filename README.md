# AI Resume Screening & Ranking Agent

## What it does

Takes one Job Description and multiple PDF/DOCX/TXT resumes and produces an ordered, scored shortlist.

Pipeline:

Job Description + Resumes -> Parsing -> Skill Extraction -> Sentence Transformer Similarity -> Weighted Scoring -> Ranking -> Explanation -> CSV/JSON

## Scoring

- Skills Match: 40%
- NLP Semantic Similarity: 30%
- Experience: 20%
- Education: 10%

The numerical ranking is deterministic and does not depend on an LLM. OpenAI is optional and only improves the natural-language explanation.

## Windows: run directly

Open PowerShell in this folder:

```powershell
py -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m src.main
```

The first run downloads `all-MiniLM-L6-v2`.

Results:
- `output/ranked_candidates.csv`
- `output/ranked_candidates.json`

## Web UI

```powershell
streamlit run app.py
```

Upload the included Job Description and 10+ resumes.

## Optional OpenAI

Copy `.env.example` to `.env` and set:

```text
OPENAI_API_KEY=your_key
OPENAI_MODEL=gpt-4o-mini
```

The project works without this key.

## Project structure

```text
resume-screening-agent/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── data/
│   ├── job_description.txt
│   └── resumes/
├── output/
└── src/
    ├── __init__.py
    ├── parser.py
    ├── skill_extractor.py
    ├── similarity.py
    ├── scorer.py
    ├── ranker.py
    ├── llm_reasoner.py
    └── main.py
```

## Tradeoffs

The skill extractor uses an explicit skill dictionary, which is transparent but must be extended for new skills.

Sentence Transformers gives semantic matching instead of only exact keyword matching.

The LLM is optional and does not control the numeric ranking.

Scanned image-only PDFs are not OCR'd in this version.

## Challenge deliverables

- JD: `data/job_description.txt`
- 10 sample resumes: `data/resumes/`
- Ranked output: generated in `output/`
- Scoring explanation: this README
- Runnable CLI: `python -m src.main`
- Runnable UI: `streamlit run app.py`
