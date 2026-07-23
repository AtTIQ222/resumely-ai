KEYWORDS = {
    "software engineer": ["python", "javascript", "sql", "git", "api", "testing", "cloud", "docker"],
    "product manager": ["roadmap", "strategy", "analytics", "stakeholder", "agile", "research", "launch"],
    "marketing": ["seo", "campaign", "content", "analytics", "conversion", "brand", "social"],
    "general application": ["communication", "leadership", "project", "results", "team", "managed", "developed"]
}

def keywords_for(role):
    role = role.lower()
    return next((words for name, words in KEYWORDS.items() if name in role), KEYWORDS["general application"])
