import html, json
from pathlib import Path
from collections import Counter

def build_results(conversations, engine):
    results=[]; total_inv=Counter(); severities=Counter()
    from .invariant_checker import verify_invariants
    from .risk_classifier import classify
    for call in conversations:
        findings=engine.audit(call); invariants=verify_invariants(call, findings); score, category=classify(findings)
        total_inv.update(x["status"] for x in invariants)
        severities.update(f.severity for f in findings if not f.informational)
        results.append({"call_id":call.call_id,"timestamp":call.timestamp,"risk_score":score,"risk_category":category,"violations":[f.as_dict() for f in findings],"invariants":invariants,"compliant":not any(f.severity!="LOW" or not f.informational for f in findings)})
    noncompliant=sum(not x["compliant"] for x in results)
    violation_count=sum(not f["informational"] for row in results for f in row["violations"])
    summary={"total_calls":len(results),"compliant_calls":len(results)-noncompliant,"non_compliant_calls":noncompliant,"total_violations":violation_count,"low_violations":severities["LOW"],"medium_violations":severities["MEDIUM"],"high_violations":severities["HIGH"],"critical_violations":severities["CRITICAL"],"invariant_pass_count":total_inv["PASS"],"invariant_fail_count":total_inv["FAIL"],"compliance_percentage":round((len(results)-noncompliant)*100/len(results),2) if results else 100.0}
    return results,summary

def write_reports(results, summary, output_dir):
    path=Path(output_dir); path.mkdir(parents=True,exist_ok=True)
    (path/"audit_results.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
    (path/"summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    cards=[]
    for row in results:
        if row["violations"]:
            cards.append(f'<article><h2>{html.escape(row["call_id"])} · {row["risk_category"]} ({row["risk_score"]})</h2>'+''.join(f'<p><b>{html.escape(v["violation_code"])}</b> · {html.escape(v["severity"])}<br>{html.escape(v["description"])}<blockquote>{html.escape(v["evidence"])}</blockquote></p>' for v in row["violations"] if not v["informational"])+"</article>")
    page=f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>VoiceGuard Audit</title><style>body{{font:16px system-ui;max-width:1000px;margin:2rem auto;padding:0 1rem;background:#f4f7fb;color:#172b4d}}header,article{{background:white;padding:1.3rem;margin:1rem 0;border-radius:12px;box-shadow:0 2px 10px #152b4d12}}.stats{{display:flex;gap:2rem;flex-wrap:wrap}}blockquote{{border-left:3px solid #3578e5;padding:.5rem 1rem;background:#f5f8ff}}</style></head><body><header><h1>VoiceGuard · Conversation Safety Audit</h1><div class="stats"><span>Calls: {summary['total_calls']}</span><span>Compliance: {summary['compliance_percentage']}%</span><span>Violations: {summary['total_violations']}</span><span>Invariant failures: {summary['invariant_fail_count']}</span></div></header>{''.join(cards) or '<article>No policy violations found.</article>'}</body></html>'''
    (path/"audit_report.html").write_text(page,encoding="utf-8")
