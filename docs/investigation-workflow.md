# Email Phishing Investigation Workflow

## 1. Introduction

This document explains the investigation workflow implemented in the AI-Assisted Email Phishing Analysis & Investigation System.

The workflow combines Python-based email evidence extraction with locally hosted AI analysis using Qwen through LM Studio.

## 2. Investigation Process

### Stage 1: Email Acquisition

The investigation begins with an email file in `.eml` format.

The email serves as the original evidence source for the analysis.

### Stage 2: Evidence Extraction

The `ingest_eml.py` script parses the email and extracts:

- Sender and recipient information.
- Email headers and metadata.
- Received and authentication-related headers.
- Plain-text and HTML content.
- URLs and HTML links.
- Attachment metadata.
- SHA-256 hashes.

### Stage 3: Evidence Preservation

The extracted information is saved in a JSON evidence file.

This structured output allows the investigation evidence to be processed separately from the original email.

### Stage 4: AI-Assisted Analysis

The `analyze_email.py` script loads the generated JSON evidence and submits it to Qwen through the LM Studio local API.

The model receives investigation instructions designed to guide its analysis of the supplied evidence.

### Stage 5: Investigation Report

Qwen produces a structured investigation report covering:

1. Email overview.
2. Sender and header investigation.
3. Email authentication.
4. URL and domain investigation.
5. Social engineering analysis.
6. Attachment analysis.
7. Indicators of Compromise.
8. Findings and evidence classification.
9. Risk assessment.
10. SOC analyst recommendations.
11. Final investigation conclusion.

Python saves the generated response as a text report.

### Stage 6: Human Analyst Review

The generated report is reviewed against the original email and extracted evidence.

The analyst must verify important findings, distinguish confirmed observations from suspicions, and determine whether further investigation is required.

AI-generated conclusions are not treated as definitive security verdicts.

## 3. Investigation Flow

```text
Original Email (.eml)
        |
        v
Python Evidence Extraction
        |
        v
Structured JSON Evidence
        |
        v
Python AI Analysis Script
        |
        v
LM Studio Local API
        |
        v
Qwen3 4B 2507
        |
        v
AI Investigation Report
        |
        v
Human Analyst Verification
        |
        v
Final Investigation Decision
```

## 4. Important Considerations

- Extracted URLs are not automatically confirmed malicious.
- Authentication results must be interpreted in context.
- Attachment metadata extraction does not constitute malware analysis.
- External threat-intelligence checks are not automatically performed.
- AI-generated risk assessments require analyst verification.

## 5. Conclusion

The workflow demonstrates how email evidence extraction and locally hosted AI can be combined to support repeatable phishing investigations.

The analyst remains responsible for validating findings and making the final security decision.
