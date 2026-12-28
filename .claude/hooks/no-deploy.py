import json, re, sys

command = json.load(sys.stdin)["tool_input"].get("command", "")
if re.search(r"\bterraform\b.*\b(apply|destroy)\b|\bmake\b.*\bdeploy\b", command):
    print("Blocked: deploys go through the pipeline, not this terminal.", file=sys.stderr)
    sys.exit(2)
