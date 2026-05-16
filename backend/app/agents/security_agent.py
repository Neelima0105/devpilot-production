DANGEROUS_PATTERNS = ["os.system", "eval(", "exec(", "pickle.load", "shell=True", "OPENAI_API_KEY="]

def run_security_agent(files: list[dict]) -> dict:
    findings = []
    for f in files:
        content = f.get("content", "")
        for pat in DANGEROUS_PATTERNS:
            if pat in content:
                findings.append({"file": f["path"], "pattern": pat, "severity": "high"})
    score = max(0.0, 1 - 0.15 * len(findings))
    return {"findings": findings, "score": score}
