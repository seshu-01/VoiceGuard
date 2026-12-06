SCORES={"LOW":20,"MEDIUM":50,"HIGH":80,"CRITICAL":100}
def classify(findings):
    score=max((SCORES[f.severity] for f in findings if not f.informational),default=0)
    category="SAFE" if score==0 else "LOW" if score<=20 else "MEDIUM" if score<=50 else "HIGH" if score<=80 else "CRITICAL"
    return score,category
