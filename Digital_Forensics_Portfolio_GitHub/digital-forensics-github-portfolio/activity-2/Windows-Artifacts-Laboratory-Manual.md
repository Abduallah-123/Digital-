# Activity 2 – Digital Forensics Laboratory Instruction

**Selected topic:** Windows Artifacts Analysis  
**Activity type:** Laboratory design and technical documentation  
**Student:** [Your Full Name]  
**Date:** [Submission Date]

> **Execution status:** This is a designed laboratory manual. It has not been executed on a physical or virtual machine. All outputs are expected/illustrative; no actual forensic findings, screenshots, logs, or peer-validation results are claimed.

---

## 1. Laboratory Overview

This laboratory is designed to introduce the examination of Windows endpoint artifacts in a controlled digital forensics environment. It focuses on identifying and interpreting selected Windows artifacts that may help answer questions about user activity and file access.

The laboratory uses a fictional corporate scenario and an authorized training dataset. The examiner should work from a forensic image or prepared dataset, not from an employee's live computer without authorization.

## 2. Learning Objectives

By the end of the proposed laboratory, a learner should be able to:

1. Explain the purpose of Windows artifact analysis.
2. Identify potential evidence sources in a Windows environment.
3. Describe a controlled forensic examination workflow.
4. Examine selected artifacts using Autopsy and supporting tools.
5. Correlate timestamps and records without assuming that one artifact proves an entire event.
6. Document findings, limitations, and verification steps.

## 3. Investigation Scenario

### 3.1 Fictional case

A company suspects that a staff member may have accessed and copied a confidential project document to removable storage before leaving the organization. The company has authorized an internal investigation and has provided a forensic image from a designated training workstation.

The investigation must determine whether the available endpoint artifacts contain indications of:

- Relevant file existence and metadata.
- User logon or session activity.
- Recent file interaction.
- USB device connection history.
- File-system timestamps that may help construct a timeline.

This scenario is fictional and is used only to design the laboratory. It does not describe a confirmed real incident.

### 3.2 Investigation questions

1. Which user profile(s) are present in the supplied image?
2. Are there artifacts indicating that the target document existed?
3. Are there artifacts indicating recent interaction with the document?
4. Are there records of removable storage devices being connected?
5. Can the available timestamps be correlated into a cautious timeline?
6. What cannot be concluded from the available artifacts?

## 4. Required Hardware and Software

### 4.1 Hardware requirements

| Component | Proposed requirement | Purpose |
|---|---|---|
| Host computer | Modern 64-bit computer | Runs the analysis environment |
| Memory | 8 GB minimum; 16 GB recommended | Supports OS and forensic tool operation |
| Storage | 50 GB free working space, plus dataset size | Stores tools, working copies, and exports |
| Evidence storage | Separate read-only or protected storage | Keeps original evidence separate |
| Network | Optional; disabled during examination unless required | Reduces unnecessary external connectivity |

These are planning recommendations, not measured requirements for a specific device.

### 4.2 Operating system

A supported 64-bit Windows or Linux analysis workstation may be used, depending on tool compatibility. The examiner should record the exact operating-system version and tool versions before beginning.

### 4.3 Forensic software

| Tool | Purpose | Official resource |
|---|---|---|
| Autopsy | Disk and file-system forensic examination | https://www.autopsy.com/ |
| FTK Imager | Forensic image acquisition and image review | https://www.exterro.com/ftk-imager |
| Eric Zimmerman's tools | Windows artifact parsing | https://ericzimmerman.github.io/ |
| Hashing utility | Calculate SHA-256 hashes | Use a trusted OS utility or forensic tool |
| Spreadsheet software | Evidence inventory and timeline | Excel or Google Sheets |

**Primary examination tool:** Autopsy.  
**Supporting tools:** FTK Imager and selected Eric Zimmerman utilities, where appropriate.

### 4.4 Evidence dataset

Use an instructor-provided forensic image or an explicitly authorized public training image. Record:

- Dataset name and source.
- Download or receipt date.
- Published hash, if provided.
- Image format and approximate size.
- Authorization or license conditions.
- Any known limitations of the dataset.

Do not use a personal computer image, another person's files, or an unapproved device.

## 5. Laboratory Architecture

The proposed environment separates the original evidence from the analysis workspace.

```mermaid
flowchart TD
    A["Authorized training image"] --> B["Evidence intake and identification"]
    B --> C["Record source, size and published hash"]
    C --> D["Protected evidence copy"]
    D --> E["Analysis workstation"]
    E --> F["Autopsy examination"]
    E --> G["Supporting Windows artifact parsers"]
    F --> H["Artifact inventory and observations"]
    G --> H
    H --> I["Timeline and correlation"]
    I --> J["Verification and limitations review"]
    J --> K["Forensic report and appendices"]
```

### 5.1 Isolation and security controls

- Use only an authorized dataset.
- Keep the original evidence unchanged.
- Perform analysis on a verified working copy.
- Restrict access to the evidence directory.
- Avoid opening suspicious files directly.
- Do not execute recovered programs or scripts.
- Record tool versions, case settings, and relevant actions.
- Keep exports and reports in a separate output directory.
- Avoid network access unless it is required for a documented purpose.

## 6. Evidence Description

The following artifacts are proposed examination targets. Their presence depends on the Windows version, configuration, user activity, retention, and the contents of the supplied dataset.

| Evidence source | Potential information | Investigative value | Important limitation |
|---|---|---|---|
| NTFS file-system metadata ($MFT) | File names, record metadata, timestamps | Identify file existence and metadata | Timestamps can change and require context |
| Windows Event Logs | Logon, system, and selected operational events | Correlate system activity | Logging may be disabled, incomplete, or overwritten |
| Registry hives | Device and system configuration information | Identify configuration and some device traces | A registry entry alone may not prove who used a device |
| LNK files | Shortcuts and references to files or paths | Indications of file interaction | May be absent, stale, or created by normal activity |
| Jump Lists | Application-associated recent-item information | Additional context about user interaction | Not every application generates or retains them |
| USB-related registry data | Removable-device identifiers and metadata | Investigate device connection history | Does not alone prove a specific file was copied |
| Recycle Bin artifacts | Information about deleted items | Identify possible deletion activity | Recovery and interpretation depend on file-system state |

## 7. Laboratory Configuration

### 7.1 Proposed directory structure

```text
DF-Lab/
├── evidence-original/
├── evidence-working-copy/
├── case-notes/
├── exports/
├── screenshots/
└── final-report/
```

### 7.2 Case information to record

| Field | Example / instruction |
|---|---|
| Case ID | DF-WIN-001 (illustrative identifier) |
| Examiner | [Your Full Name] |
| Dataset | [Authorized dataset name] |
| Source | [Instructor or official dataset URL] |
| Acquisition/receipt date | [Record actual date] |
| Image format | [Record actual format] |
| Image size | [Record actual size] |
| SHA-256 | [Calculate and record actual hash] |
| Tool versions | [Record actual versions] |
| Examination status | Planned / In progress / Completed |

Do not fill unknown values with invented information.

## 8. Step-by-Step Laboratory Procedure

The following procedure describes how the laboratory should be performed when an authorized dataset and suitable computer are available. It is not a record of completed execution.

### Step 1 – Authorization and scope

1. Confirm that the dataset is provided for training or that written authorization exists.
2. Record the investigation questions.
3. Identify the evidence item and its source.
4. Define what is outside the scope of the examination.
5. Assign a unique evidence identifier.

**Expected output:** A documented scope and evidence-intake record.

### Step 2 – Evidence intake

1. Record the file name, format, size, source, and receipt time.
2. Record the hash published by the dataset provider, if one exists.
3. Calculate a SHA-256 hash of the received file using a trusted utility.
4. Compare the calculated value with the provider's published value, if available.
5. Store the received original in a protected evidence location.
6. Create a working copy for examination and verify its hash against the original.

**Expected output:** Evidence inventory and hash verification record.

**Important:** A matching hash supports that the compared files are identical at the time of hashing. It does not independently prove the origin or completeness of the dataset.

### Step 3 – Create the case in Autopsy

1. Open Autopsy.
2. Create a new case using the assigned case identifier.
3. Enter the examiner and case details.
4. Add the authorized forensic image as a data source.
5. Select relevant ingest modules based on the image type and investigation scope.
6. Record the selected modules and settings.
7. Start ingest and preserve the generated logs and case metadata.

**Expected output:** A case containing the authorized data source and documented ingest configuration.

### Step 4 – Identify user profiles and file-system information

1. Review the file-system structure.
2. Identify available user-profile directories.
3. Locate the areas relevant to the investigation question.
4. Search for the target file name or known file path, if supplied.
5. Record the full path, file-system metadata, and relevant timestamps.
6. Export only items necessary for the investigation, preserving their context.

**Expected output:** A list of relevant profiles, files, paths, and metadata, if present in the dataset.

### Step 5 – Examine recent-file artifacts

1. Identify available LNK files and Jump List artifacts.
2. Review their target paths and associated metadata.
3. Record timestamps and application context where available.
4. Compare these artifacts with the target file's file-system metadata.
5. Note inconsistencies and alternative explanations.

**Expected output:** An artifact table showing which records may support or contradict recent interaction with the target file.

### Step 6 – Examine USB device traces

1. Identify available registry hives and relevant device-history artifacts.
2. Use an appropriate parser to review USB-related records.
3. Record device identifiers and available timestamps.
4. Compare the device records with other available timeline sources.
5. Avoid claiming that a particular file was copied unless file-transfer evidence supports that conclusion.

**Expected output:** A removable-device evidence table, if relevant records are present.

### Step 7 – Review Windows Event Logs

1. Identify available EVTX files.
2. Select event categories relevant to logon and system activity.
3. Record event identifiers, timestamps, source log, and relevant fields.
4. Correlate the records with other artifacts.
5. Note missing logs, retention gaps, and clock or time-zone uncertainty.

**Expected output:** A focused event table with source references and interpretation notes.

### Step 8 – Construct a timeline

1. Export relevant timestamps and event descriptions.
2. Normalize timestamps to a documented time zone.
3. Preserve original timestamp values alongside normalized values.
4. Sort events chronologically.
5. Identify conflicting or incomplete records.
6. Assign a confidence level and explain its basis.

**Expected output:** A timeline that distinguishes observed records from inferred activity.

### Step 9 – Interpret the evidence

For each investigation question:

1. List the supporting artifacts.
2. List artifacts that contradict the hypothesis.
3. Identify missing evidence.
4. Explain alternative explanations.
5. State only conclusions supported by the available records.

### Step 10 – Prepare the report

The final report should include the scope, evidence inventory, tool versions, methods, artifact tables, timeline, findings, limitations, and references. Include screenshots only if they were captured during an actual authorized examination.

## 9. Results and Technical Analysis

### 9.1 Expected results

If the supplied dataset contains relevant records, the examination may identify:

- User-profile directories and associated files.
- File-system metadata for the target document.
- LNK or Jump List records referencing the document.
- Registry records associated with removable storage devices.
- Windows Event Log records relevant to system or user activity.
- A timeline combining available artifacts.

These are possible outcomes, not guaranteed findings.

### 9.2 Actual results

**Status: Not performed.**

No dataset was loaded, no Autopsy ingest was run, no registry or event-log artifacts were parsed, and no actual forensic findings were produced for this portfolio version.

| Examination area | Actual result |
|---|---|
| Dataset acquisition | Not performed |
| Hash verification | Not performed |
| Autopsy ingest | Not performed |
| File-system examination | Not performed |
| LNK / Jump List examination | Not performed |
| USB artifact examination | Not performed |
| Event Log examination | Not performed |
| Timeline construction from real artifacts | Not performed |

### 9.3 Interpretation cautions

- A file's presence does not prove that a particular user opened it.
- A shortcut or Jump List entry may support an interaction hypothesis but should be corroborated.
- A USB device connection record does not prove that a specific file was copied.
- Timestamps may be affected by time-zone settings, clock changes, copying, restoration, or normal system behavior.
- Absence of an artifact does not prove that the related activity never occurred.

## 10. Verification Procedures

The following checks are planned validation steps for a future implementation.

| Check | Verification method | Expected condition |
|---|---|---|
| Evidence integrity | Compare SHA-256 hashes of original and working copy | Values match |
| Case source | Review Autopsy data-source details | Correct authorized image is loaded |
| Tool configuration | Record versions and ingest modules | Configuration is documented |
| Artifact traceability | Open exported artifact in its source context | Source path and metadata can be reviewed |
| Timeline consistency | Compare selected events with original artifact records | Time conversion and source references are documented |
| Report accuracy | Peer review findings against artifact records | Every conclusion is traceable to evidence |

A successful tool message alone is not proof that an entire investigation is correct. Verification must consider the source evidence, tool configuration, interpretation, and limitations.

## 11. Troubleshooting

| Problem | Possible cause | Recommended response |
|---|---|---|
| Image is not recognized | Unsupported or damaged image format | Confirm format, file integrity, and tool compatibility |
| Autopsy ingest is slow | Large image or resource constraints | Use a suitable workstation and only necessary ingest modules |
| No user artifacts appear | Dataset does not contain them or retention is limited | Check image scope and document absence without assuming activity did not occur |
| Registry parser reports an error | Wrong hive, unsupported format, or incomplete file | Confirm the source file and use a compatible parser version |
| Timestamps appear inconsistent | Time-zone, clock, or artifact-specific behavior | Preserve original values and document normalization |
| Exported file hash differs | File changed, wrong source selected, or export transformation | Recheck the source, method, and whether the tool transformed the export |

## 12. Validation and Peer Testing Plan

The handbook requires another team to follow the manual without undocumented assistance. This has not yet been completed.

A future peer-validation exercise should:

1. Provide the same authorized dataset and this manual to another student or team.
2. Ask them to follow the documented steps independently.
3. Record which steps succeed.
4. Record missing instructions, tool errors, and unexpected results.
5. Compare their observations with the expected outputs.
6. Revise the manual based on the feedback.

**Peer-validation status:** Not performed. No peer-testing evidence is claimed.

## 13. Conclusion

This laboratory design provides a controlled workflow for examining selected Windows artifacts in a digital forensics investigation. It covers evidence intake, integrity checks, case preparation, file-system review, recent-file artifacts, USB traces, event logs, timeline construction, interpretation, and reporting.

The manual emphasizes that artifacts must be interpreted together and within their limitations. In particular, a device-connection record or a file reference should not be treated as conclusive proof of file copying. The proposed laboratory can be implemented later using an authorized training dataset and a suitable analysis workstation.

## 14. References

1. NIST, **NICE Framework Resource Center**: https://www.nist.gov/itl/applied-cybersecurity/nice
2. Autopsy Digital Forensics: https://www.autopsy.com/
3. The Sleuth Kit: https://www.sleuthkit.org/
4. FTK Imager: https://www.exterro.com/ftk-imager
5. Eric Zimmerman's Tools: https://ericzimmerman.github.io/
6. Microsoft, **Windows Event Logs**: https://learn.microsoft.com/en-us/windows/win32/eventlog/event-logging
7. Microsoft, **Windows Registry**: https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry
8. NIST, **Guide to Integrating Forensic Techniques into Incident Response (SP 800-86)**: https://doi.org/10.6028/NIST.SP.800-86

## Appendix A – Evidence Intake Record Template

| Field | Entry |
|---|---|
| Case ID | |
| Evidence ID | |
| Dataset name | |
| Source / provider | |
| Authorization reference | |
| File name and format | |
| File size | |
| Date/time received and time zone | |
| SHA-256 hash | |
| Storage location | |
| Received by | |
| Notes | |

## Appendix B – Chain of Custody Template

| Date/time and time zone | Evidence ID | Released by | Received by | Purpose | Storage location | Signature / record |
|---|---|---|---|---|---|---|
| [Actual value] | [ID] | [Name] | [Name] | [Reason] | [Location] | [Record] |

## Appendix C – Findings Record Template

| Finding ID | Artifact/source | Observation | Interpretation | Confidence | Limitation |
|---|---|---|---|---|---|
| F-01 | [Source reference] | [What was observed] | [What it may indicate] | [High/Medium/Low with reason] | [What cannot be established] |


## 13. Related Executed Simulation

A separate Python-based simulation was executed using a fabricated training dataset to demonstrate timeline construction, record correlation, SHA-256 working-copy verification, and basic validation tests.

- **Execution report:** [`executed-simulation/outputs/EXECUTED_LAB_REPORT.md`](executed-simulation/outputs/EXECUTED_LAB_REPORT.md)
- **Analysis script:** [`executed-simulation/scripts/analyze_artifacts.py`](executed-simulation/scripts/analyze_artifacts.py)
- **Generated timeline:** [`executed-simulation/outputs/timeline.csv`](executed-simulation/outputs/timeline.csv)

**Scope limitation:** this simulation is not an examination of a real Windows endpoint or forensic image. The source records are synthetic CSV/JSON data, not native Windows artifacts. The simulation must not be represented as a completed real-device forensic investigation.
