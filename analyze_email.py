
import json
import urllib.request

# ==========================================
# 1. LOAD EXTRACTED EMAIL EVIDENCE
# ==========================================

with open("sample 2.evidence.json", "r", encoding="utf-8") as file:
    evidence = json.load(file)


# ==========================================
# 2. AI INVESTIGATION PROMPT
# ==========================================

prompt = f"""
ROLE:

You are an experienced SOC analyst specializing in phishing
investigation, email security, and digital evidence analysis.

OBJECTIVE:

Investigate the supplied email evidence and produce a professional,
accurate, evidence-based SOC phishing investigation report.

STRICT INVESTIGATION RULES:

1. Base every finding on the supplied email evidence.
2. Never invent email headers, authentication results, IP addresses,
   domains, URLs, attachment details, or threat-intelligence results.
3. Do not claim VirusTotal, AbuseIPDB, MXToolbox or other external
   services were checked unless their results are provided.
4. Separate confirmed facts from suspicious indicators and assumptions.
5. If information is unavailable, explicitly state:
   "Not available in supplied evidence."
6. Do not describe a domain as fake, non-existent or malicious
   without supporting evidence.
7. SPF or DKIM passing does not prove that an email is trustworthy.
8. A URL shortener alone does not prove phishing.
9. Do not claim an attack is targeted without supporting evidence.
10. Never present suspicion as a confirmed finding.

INVESTIGATION REQUIREMENTS:

1. EMAIL OVERVIEW
   - Sender
   - Recipient
   - Subject
   - Date
   - Message ID
   - Email SHA-256

2. SENDER AND HEADER INVESTIGATION
   - Examine From, Reply-To and Return-Path.
   - Examine Received headers.
   - Identify inconsistencies where supported.
   - Distinguish observed values from interpretations.

3. EMAIL AUTHENTICATION
   - Examine SPF, DKIM and DMARC where evidence exists.
   - Explain the actual supplied authentication results.
   - Identify missing authentication information.
   - Do not assume authentication passed or failed.

4. URL AND DOMAIN INVESTIGATION
   - List extracted URLs and domains.
   - Identify URL shorteners.
   - Explain suspicious characteristics.
   - Distinguish extracted URLs from verified malicious URLs.
   - State when redirect destinations are unknown.

5. SOCIAL ENGINEERING ANALYSIS
   - Examine urgency, impersonation, deceptive offers,
     suspicious requests and other observed indicators.
   - Support findings with evidence from the email.

6. ATTACHMENT ANALYSIS
   - List available attachment metadata.
   - Include filenames, content types, sizes and hashes.
   - Do not declare an attachment malicious based on its filename.
   - State whether actual attachment analysis was performed.

7. INDICATORS OF COMPROMISE (IOCs)
   - List observed sender addresses.
   - List observed domains and URLs.
   - List observed IP addresses.
   - Include available SHA-256 hashes.
   - Do not invent missing indicators.

8. FINDINGS AND EVIDENCE

   Organize findings into:
   - Confirmed observations
   - Suspicious indicators
   - Unverified findings
   - Information gaps

   Explain the evidence supporting every important conclusion.

9. RISK ASSESSMENT

   Assign one rating:
   LOW, MEDIUM, HIGH or CRITICAL.

   Explain the reasons for the rating.
   Do not automatically classify an email as malicious
   simply because it contains suspicious characteristics.

10. SOC ANALYST RECOMMENDATIONS
    - Provide practical investigation and response steps.
    - Separate immediate precautions from actions requiring
      further verification.

11. FINAL CONCLUSION
    Summarize the investigation.
    State what is confirmed, what remains uncertain,
    and what additional investigation is required.

REPORTING REQUIREMENTS:
- Use professional SOC investigation language.
- Use clear section headings.
- Be precise and concise.
- Never fabricate findings.
- Make uncertainty explicit.
- Preserve the distinction between AI assessment
  and human analyst decision-making.

EMAIL EVIDENCE:
{json.dumps(evidence, indent=2)}
"""


# ==========================================
# 3. PREPARE QWEN API REQUEST
# ==========================================

payload = {
    "model": "qwen/qwen3-4b-2507",
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ],
    "temperature": 0.2,
    "max_tokens": 2500
}


request = urllib.request.Request(
    "http://127.0.0.1:1234/v1/chat/completions",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)


# ==========================================
# 4. SEND EVIDENCE TO QWEN AND SAVE REPORT
# ==========================================

try:
    with urllib.request.urlopen(request, timeout=900) as response:
        result = json.loads(response.read().decode("utf-8"))

    analysis = result["choices"][0]["message"]["content"]

    with open("sample 2.ai_analysis.txt", "w", encoding="utf-8") as file:
        file.write(analysis)

    print("AI phishing analysis completed!")
    print("Report saved to sample 2.ai_analysis.txt")

except Exception as error:
    print("Analysis failed:", error)
