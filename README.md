# AI-Assisted Email Phishing Analysis & Investigation System
**Developer:** Kenzorix  
**Category:** Cybersecurity | SOC | Email Security | AI-Assisted Investigation  
**Status:** Working Prototype

## 1. Overview

The AI-Assisted Email Phishing Analysis & Investigation System is a Python-based project that combines automated email evidence extraction with a locally hosted Large Language Model (LLM).

The system processes `.eml` files, extracts relevant email information, stores the evidence in JSON format, and submits the extracted evidence to a local Qwen model for AI-assisted phishing analysis.

The objective is to demonstrate how Python automation and locally hosted AI can support SOC analysts during email security investigations.

## 2. Project Objectives

- Automate email evidence extraction.
- Extract email headers, sender information and URLs.
- Identify attachment metadata and calculate file hashes.
- Store extracted evidence in structured JSON.
- Integrate a local LLM for preliminary email analysis.
- Generate structured phishing investigation reports.
- Demonstrate AI-assisted SOC investigation workflows.

## 3. Technologies Used

| **Technology** | **Purpose** |
|---|---|
| Python | Email parsing and automation |
| LM Studio | Local AI model hosting |
| Qwen3 4B 2507 | AI-assisted analysis |
| JSON | Evidence storage |
| HTTP API | Python-to-model communication |
| Windows 11 | Main development environment |
| VirtualBox | Virtualization and virtual machine management |
| Ubuntu Linux | Linux virtual machine environment for cybersecurity lab activities |

## 4. System Workflow

1. **Email Input:** An `.eml` file is supplied.
2. **Evidence Extraction:** Python extracts email headers, metadata, URLs, body content and attachment information.
3. **Evidence Storage:** Extracted information is saved in JSON format.
4. **AI Processing:** Python submits the structured evidence to Qwen through the LM Studio local API.
5. **AI Analysis:** Qwen examines the evidence using SOC investigation instructions.
6. **Report Generation:** The generated analysis is saved as a text report.
7. **Analyst Review:** A human analyst validates the findings and determines the appropriate response.

## 5. Project Components

### `ingest_eml.py`

Responsible for parsing `.eml` files and extracting:

- Sender and recipient information.
- Subject, date and Message-ID.
- From, Reply-To and Return-Path headers.
- Received and authentication-related headers.
- Plain-text and HTML email bodies.
- URLs and HTML links.
- Attachment metadata.
- SHA-256 hashes.

The extracted evidence is saved in JSON format.

### `analyze_email.py`

Responsible for AI integration and report generation.

It:
- Loads the extracted JSON evidence.
- Constructs a structured investigation prompt.
- Sends the evidence to the local Qwen model.
- Receives the AI-generated analysis.
- Saves the result as a text report.

## 6. AI Investigation Scope

The investigation prompt guides Qwen to examine:

1. Email overview.
2. Sender and header analysis.
3. Email authentication.
4. URL and domain analysis.
5. Social engineering indicators.
6. Attachment analysis.
7. Indicators of Compromise (IOCs).
8. Findings and evidence classification:
   - Confirmed observations.
   - Suspicious indicators.
   - Unverified information.
   - Information gaps.
9. Risk assessment.
10. SOC response recommendations.
11. Final investigation conclusion.

The system uses prompt engineering to guide the model's output. The model has not been fine-tuned or retrained.

## 7. How to Run

### Requirements

- Python 3.
- LM Studio installed.
- Qwen3 4B 2507 model downloaded and loaded.
- LM Studio local server running on port `1234`.

### Step 1: Extract email evidence

Place an `.eml` file in the project directory and run:

```bash
python ingest_eml.py "sample.eml"
```

This generates a JSON evidence file.

### Step 2: Run AI analysis

With the LM Studio server running, execute:

```bash
python analyze_email.py
```

The script submits the extracted evidence to Qwen and saves the AI-generated report.

## 8. Evidence Handling and Validation

The system separates evidence extraction from AI interpretation.

Python extracts and preserves the available email information, while Qwen interprets the supplied evidence.

This separation makes the investigation workflow easier to inspect and validate.

AI-generated conclusions should always be compared against the original email evidence.

### Manual Investigation

In addition to automated evidence extraction and AI-assisted analysis, the investigation included manual examination of the suspicious email using external security analysis tools.

The manual investigation was performed to provide additional context and independently examine indicators identified during the investigation.

The results of external tools were treated as supporting intelligence rather than definitive proof of malicious activity.

### Manual Investigation

In addition to automated evidence extraction and AI-assisted analysis, I conducted a manual investigation of the suspicious email using external security analysis tools.

The manual investigation involved:
- **Email Header Analysis:** Examined the raw email headers, sender information, routing details and available email authentication results.
- **VirusTotal:** Checked the identified IP address against available threat-intelligence data to review its reputation and detection results.
- **CheckPhish:** Submitted the suspicious URL for phishing analysis.
- **CyberChef:** Used URL Decode and Defang URL operations to examine and safely represent URL indicators.
- **AbuseIPDB:** Attempted an IP reputation check to gather additional threat-intelligence information. The check could not be completed successfully.

The findings from these tools provided additional context for the investigation. Their results were treated as supporting intelligence rather than definitive proof of malicious activity.

The manual findings were considered alongside the Python-extracted evidence and AI-generated analysis as part of a **human-led investigation workflow, in which AI assists rather than replaces the analyst**. The analyst remains responsible for validating findings, interpreting evidence and making the final security assessment.

## 9. Testing Observations and Limitations

During testing, the Qwen 4B model occasionally produced unsupported claims, including incorrect interpretations of domain formats and email authentication results.

This demonstrates an important limitation of using smaller language models for security investigations.

The current implementation uses evidence-focused prompt instructions and requires human analyst review. Additional deterministic Python validation of extracted facts has been identified as a future improvement but has not yet been fully implemented and tested.

Other limitations include:

- AI findings require human verification.
- The model may misinterpret or overlook evidence.
- External threat-intelligence checks are not automatically performed unless separately integrated.
- Extracting a shortened URL does not establish its final redirect destination.
- The prototype does not automatically quarantine emails or perform mailbox remediation.
- The system is not a production-ready SOC platform.
- Longer AI responses may require additional generation time and memory.

## 10. Future Improvements

- Deterministic Python validation of authentication results and extracted indicators.
- Automated URL reputation checks.
- Threat-intelligence enrichment.
- Improved IOC analysis.
- Markdown and PDF report generation.
- Analyst feedback and false-positive classification.
- Splunk integration.
- SOAR automation.

 
## 11. Investigation Screenshots

### Original Email Evidence
![Original Suspicious Email](screenshots/01-original-suspicious-email.png)

### Raw Email Headers
![Raw Email Headers](screenshots/02-raw-email-headers.png)

### Extracted Email Evidence
![Email Evidence JSON](screenshots/03-email-evidence-json.png)

### VirusTotal Analysis
![VirusTotal Analysis](screenshots/virustotal_ip%20analysis.png)

### CheckPhish Analysis
![CheckPhish Analysis](screenshots/checkfish%20url%20report.png)

### CyberChef URL Analysis
![CyberChef Analysis](screenshots/cyberchef-url-analysis.png)

### LM Studio Local API Server
![LM Studio API Server](screenshots/lm-studio-local-api-server.png)

### Qwen Model Interface
![Qwen Model Interface](screenshots/lm-studio-qwen-model-interface.png)

### AI Analysis Execution
![AI Analysis Execution](./screenshots/ai%20analysis_execution.png)

### AI Analysis Execution - Additional Evidence
![AI Analysis Execution](screenshots/ai-analysis-execution-v2.png)


## 12. Conclusion

This project demonstrates how Python automation and locally hosted AI can be combined to support email phishing investigations.

By separating evidence extraction from AI interpretation, the system provides a foundation for repeatable and analyst-reviewed email security analysis.

The final security assessment remains the responsibility of the human analyst.
