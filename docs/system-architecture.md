# System Architecture

## 1. Overview

The AI-Assisted Email Phishing Analysis & Investigation System uses a two-stage processing architecture combining Python-based email evidence extraction with locally hosted AI analysis.

The architecture separates evidence collection from AI interpretation.

## 2. Architecture Components

### Email Input
The system accepts email files in `.eml` format.

### Evidence Extraction — `ingest_eml.py`
Python parses the email and extracts:
- Email headers and metadata.
- Sender and recipient information.
- Received and authentication-related headers.
- Plain-text and HTML content.
- URLs and HTML links.
- Attachment metadata and SHA-256 hashes.

### Evidence Storage — JSON
The extracted information is saved in a structured JSON file for subsequent processing.

### AI Analysis — `analyze_email.py`
Python loads the JSON evidence and submits it to Qwen through the LM Studio local HTTP API.

### Report Generation
Qwen returns an AI-generated investigation report, which Python saves as a text file.

### Human Analyst Review
The analyst reviews the generated findings, validates the evidence and determines the appropriate security response.

## 3. Processing Flow

1. Email file is supplied.
2. Python extracts the available evidence.
3. Evidence is saved in JSON format.
4. Python sends the JSON evidence to LM Studio.
5. Qwen analyses the supplied information.
6. Python saves the generated report.
7. A human analyst reviews the results.

## 4. Technology Architecture

| Component | Technology |
|---|---|
| Email parsing | Python |
| Evidence format | JSON |
| AI model hosting | LM Studio |
| Language model | Qwen3 4B 2507 |
| Communication | Local HTTP API |
| Development environment | Windows |

## 5. Architecture Principle

The system distinguishes between extracted evidence and AI-generated interpretation.

Python handles evidence extraction and storage, while Qwen provides preliminary analysis. Human verification remains necessary before any security decision is made.

## 6. Current Scope

This is a local working prototype. It does not automatically perform external threat-intelligence enrichment, email quarantine or production SOAR response actions.
