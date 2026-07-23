import re
from services.keywords import keywords_for

def analyze(text, role="General application"):
    clean = text.lower()
    keywords = keywords_for(role)
    found = [word for word in keywords if re.search(r"\b" + re.escape(word) + r"\b", clean)]
    missing = [word for word in keywords if word not in found]
    sections = {"Contact info": bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", text)), "Experience": "experience" in clean or "work history" in clean, "Skills": "skill" in clean, "Education": "education" in clean}
    section_score = round(sum(sections.values()) / len(sections) * 100)
    keyword_score = round(len(found) / len(keywords) * 100)
    format_score = min(100, 55 + (10 if len(text) > 700 else 0) + (15 if "bullet" not in clean else 0) + (20 if len(text.split()) > 150 else 0))
    score = round(keyword_score * .45 + section_score * .3 + format_score * .25)
    return {"score": score, "keyword_score": keyword_score, "section_score": section_score, "format_score": format_score, "found": found, "missing": missing, "sections": sections, "word_count": len(text.split()), "recommendations": [f"Add evidence for: {', '.join(missing[:4])}." if missing else "Great keyword coverage.", "Use measurable outcomes in your experience bullets.", "Keep formatting simple so ATS systems can parse it reliably."]}
