import re

def experience_years(text):
    patterns=[r"(\d+(?:\.\d+)?)\s*\+?\s*years?\s*(?:of)?\s*experience",
              r"experience\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*\+?\s*years?"]
    vals=[]
    for p in patterns:
        vals += [float(x) for x in re.findall(p,text.lower())]
    return max(vals) if vals else 0.0

def required_experience(jd):
    m=re.findall(r"(\d+(?:\.\d+)?)\s*\+?\s*years?\s*(?:of)?\s*experience",jd.lower())
    return max([float(x) for x in m],default=0.0)

def experience_score(candidate,required):
    if required<=0:return 100 if candidate>0 else 70
    return round(min(candidate/required*100,100),2)

def education_score(resume,jd):
    r=resume.lower(); j=jd.lower()
    masters=any(x in r for x in ["master","mca","m.sc","msc","m.tech","mtech","mba"])
    bachelors=any(x in r for x in ["bachelor","bca","b.sc","bsc","b.tech","btech","b.e","be "])
    cs=any(x in r for x in ["computer science","computer applications","mca","bca"])
    eng=any(x in r for x in ["engineering","b.tech","btech","m.tech","mtech","b.e","be "])
    jdcs=any(x in j for x in ["computer science","computer applications"])
    jdm=any(x in j for x in ["master","mca","m.sc","msc","m.tech","mtech"])
    s=60 if jdcs and cs else 45 if jdcs and eng else 30 if jdcs and (bachelors or masters) else 50 if (bachelors or masters) else 0
    s+=40 if (not jdm or masters) else 0
    return min(s,100)

def overall(skill,similarity,experience,education):
    return round(skill*.4+similarity*.3+experience*.2+education*.1,2)

def recommendation(score):
    return "Strong Match" if score>=85 else "Good Match" if score>=70 else "Moderate Match" if score>=55 else "Low Match"
