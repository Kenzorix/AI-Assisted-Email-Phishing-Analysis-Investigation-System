
# Technical Implementation

## 1. Overview

This document explains the technical implementation of the AI-Assisted Email Phishing Analysis & Investigation System.

The system uses Python for email evidence extraction and processing, alongside a locally hosted Large Language Model for AI-assisted investigation.

## 2. System Components

### 2.1 Email Ingestion

File: `ingest_eml.py`

Responsible for:
- Reading raw `.eml` files.
- Extracting email headers and relevant content.
- Processing email information.
- Generating structured JSON evidence.

### 2.2 Evidence Processing and AI Analysis

File: `analyze_email.py`

Responsible for:
- Loading the generated JSON evidence.
- Preparing extracted information for AI analysis.
- Communicating with the locally hosted AI model.
- Processing the model's response.

### 2.3 Local AI Environment

Platform: LM Studio

Model: Qwen

LM Studio provides a local API endpoint through which the Python application communicates with the language model.

## 3. Processing Workflow

1. User supplies an `.eml` email sample.
2. Python ingestion script processes the email.
3. Extracted information is saved as JSON.
4. The analysis script loads the JSON evidence.
5. Evidence is submitted to the local AI model.
6. Qwen generates an AI-assisted analysis.

## 4. Execution Commands

Email ingestion:

```powershell
python ingest_eml.py "sample 2.eml"
```

AI analysis:

```powershell
python analyze_email.py "sample 2.evidence.json"
```

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| LM Studio | Local AI runtime |
| Qwen | Language model |
| JSON | Structured evidence |
| EML | Email input format |
| GitHub | Version control and documentation |

## 6. Implementation Status

The initial email ingestion and AI analysis workflow has been executed successfully.

Additional capabilities and validation will be documented as development progresses.
