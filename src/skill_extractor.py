import re

SKILLS={
"Python":["python"],"Java":["java"],"JavaScript":["javascript","js"],
"HTML":["html"],"CSS":["css"],"React":["react","react.js","reactjs"],
"Node.js":["node.js","nodejs"],"PHP":["php"],"Django":["django"],
"Flask":["flask"],"Spring Boot":["spring boot"],"SQL":["sql"],
"MySQL":["mysql"],"PostgreSQL":["postgresql","postgres"],"MongoDB":["mongodb","mongo"],
"Firebase":["firebase"],"Git":["git"],"GitHub":["github"],"Docker":["docker"],
"Kubernetes":["kubernetes","k8s"],"Jenkins":["jenkins"],"AWS":["aws","amazon web services"],
"Azure":["azure"],"Power BI":["power bi","powerbi"],"Tableau":["tableau"],
"Pandas":["pandas"],"NumPy":["numpy"],"scikit-learn":["scikit-learn","sklearn"],
"TensorFlow":["tensorflow"],"PyTorch":["pytorch"],"Machine Learning":["machine learning","ml"],
"Deep Learning":["deep learning"],"Data Science":["data science"],
"NLP":["nlp","natural language processing"],"REST API":["rest api","restful api"],
"Linux":["linux"],"Maven":["maven"],"Jira":["jira"],"Agile":["agile"],
"Scrum":["scrum"],"OOP":["oops","object oriented programming"],
"DSA":["dsa","data structures","algorithms"]
}

def has_skill(text,alias):
    t=re.sub(r"\s+"," ",text.lower().replace("-"," "))
    a=alias.lower().replace("-"," ")
    return bool(re.search(rf"\b{re.escape(a)}\b",t)) if len(a)<=3 else a in t

def extract_skills(text):
    return sorted(k for k,v in SKILLS.items() if any(has_skill(text,a) for a in v))

def skill_match(resume,jd):
    j=set(jd); r=set(resume)
    if not j:return {"score":0.0,"matched":[],"missing":[]}
    m=sorted(j&r); miss=sorted(j-r)
    return {"score":round(len(m)/len(j)*100,2),"matched":m,"missing":miss}
