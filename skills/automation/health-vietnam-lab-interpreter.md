---
metadata:
  name: "health-vietnam-lab-interpreter"
  version: "1.0.0"
  description: "Interpret routine blood tests and WHO Asia-Pacific nutrition metrics via Health Vietnam zero-auth Remote MCP"
  category: "automation"
  tags: ["healthcare", "clinical-labs", "nutrition", "mcp", "who-apac", "si-units"]
  author: "healthvietnam"
  created: "2026-12-16"
  updated: "2026-12-16"

requirements:
  os: ["linux", "macos", "windows"]
  packages:
    - curl
    - jq

estimated_time: "5-10 minutes"
difficulty: "beginner"
---

# Health Vietnam Clinical Lab & Nutrition Interpreter

## Overview
Connects AI agents to Health Vietnam's zero-auth Streamable HTTP Remote MCP server (`https://healthvietnam.com/mcp`) and 5 installable `SKILL.md` workflows (`CC BY 4.0`) to interpret routine blood tests (HbA1c, lipids, CKD-EPI 2021 eGFR, FIB-4, HOMA-IR), convert SI (`mmol/L`, `umol/L`) and US (`mg/dL`) lab units, and evaluate WHO Asia-Pacific BMI/TDEE targets across 8 live languages (`vi`, `en`, `zh`, `th`, `id`, `lo`, `km`, `my`) and a 15-language GitHub reference directory.

## Task Description
1. Verify unit conventions (`mmol/L` vs `mg/dL`) and inspect exact parameter requirements via `get_clinical_methodology`
2. Run deterministic clinical score calculations via `calculate_health_metric`
3. Retrieve paired evidence-based educational guides via `search_medical_guides`
4. Deliver an informational, non-diagnostic summary with canonical citations and privacy safeguards

## Prerequisites
- An MCP-compatible client (Claude Code, Cursor, Codex, VS Code, Windsurf) or `curl`
- Non-identifiable lab values or anthropometric measurements (never send names, patient IDs, or personal identifiers to the remote endpoint)

## Steps

### 1. Install the Skill Pack or Connect the Zero-Auth Remote MCP Server
```bash
# Install all 5 Health Vietnam clinical/nutrition SKILL.md skills
npx skills add healthvietnam/healthvietnam.com

# Or connect the zero-auth Streamable HTTP MCP server in Claude Code
claude mcp add --transport http health-vietnam https://healthvietnam.com/mcp
```

### 2. Inspect Clinical Methodology and Unit Requirements
```bash
curl -sS -X POST https://healthvietnam.com/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_clinical_methodology","arguments":{"tool":"egfr","lang":"en"}}}'
```

### 3. Execute Stateless Clinical Calculation and Retrieve Guides
```bash
curl -sS -X POST https://healthvietnam.com/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"calculate_health_metric","arguments":{"tool":"bmi","inputs":{"weightKg":68,"heightCm":170},"lang":"en"}}}'
```

## Expected Output
- Deterministic clinical metrics labeled with `clinicalStandard`, `formulaVersion`, and `lastMedicalReview`
- Canonical HTML citations on `https://healthvietnam.com` for user verification
- Browser-private interactive calculators at `https://healthvietnam.com/en/tools` (16 core calculators; 41 total web tools)

## Troubleshooting

### Unit Mismatch Between SI and US Laboratories
```bash
# Query methodology first to verify supported units (mmol/L vs mg/dL)
curl -sS -X POST https://healthvietnam.com/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"list_health_topics","arguments":{"lang":"en"}}}'
```

## Success Criteria
- [x] Zero-auth MCP endpoint responds to `initialize` and `tools/list` without API keys
- [x] Calculations use deterministic MCP outputs rather than mental arithmetic
- [x] Output includes laboratory reference-interval priority and non-diagnostic disclaimer
- [x] No personally identifiable health information (PII/PHI) is transmitted

## Related Skills
- `web-scraper`
- `etl-pipeline`

## References
- [Health Vietnam GitHub Repository](https://github.com/healthvietnam/healthvietnam.com)
- [Health Vietnam Clinical Tools Hub](https://healthvietnam.com/en/tools)
- [Health Vietnam MCP Setup Guide](https://github.com/healthvietnam/healthvietnam.com/blob/main/mcp/README.md)
