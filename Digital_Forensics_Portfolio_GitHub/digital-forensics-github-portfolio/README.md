# Digital Forensics Portfolio

A student portfolio containing two Digital Forensics activities: a NICE Workforce Framework analysis and a Windows-artifact laboratory design with a separately documented, executed simulation.

## Portfolio contents

### Activity 1 — NICE Workforce Framework Analysis
Reviews three digital-forensics-related NICE work roles, summarizes their responsibilities, and maps relevant knowledge, skills, and tasks. It also discusses entry-level development needs.

**File:** [`activity-1/NICE-Workforce-Analysis.md`](activity-1/NICE-Workforce-Analysis.md)

### Activity 2 — Windows Artifacts Analysis
Presents a proposed Windows forensic laboratory workflow, including evidence handling, artifact sources, tools, examination steps, reporting, and limitations.

**Lab design:** [`activity-2/Windows-Artifacts-Laboratory-Manual.md`](activity-2/Windows-Artifacts-Laboratory-Manual.md)

**Executed simulation:** [`activity-2/executed-simulation/outputs/EXECUTED_LAB_REPORT.md`](activity-2/executed-simulation/outputs/EXECUTED_LAB_REPORT.md)

The simulation script was run against a fabricated training dataset. The dataset contains synthetic CSV/JSON representations, not evidence acquired from a real Windows computer. The results demonstrate a reproducible analysis workflow only; they are not findings from a real forensic investigation. In particular, the timeline shows temporal proximity between a file-related record, a shortcut-reference record, and a USB record, but does **not** establish that a file was copied to the USB device.

## Repository structure

```text
digital-forensics-github-portfolio/
├── README.md
├── activity-1/
│   └── NICE-Workforce-Analysis.md
├── activity-2/
│   ├── Windows-Artifacts-Laboratory-Manual.md
│   └── executed-simulation/
│       ├── dataset/
│       ├── evidence-original/
│       ├── evidence-working-copy/
│       ├── outputs/
│       └── scripts/
└── diagrams/
    └── laboratory-workflow.mmd
```

## How to publish on GitHub

1. Create a new GitHub repository, for example `digital-forensics-portfolio`.
2. Extract this ZIP archive.
3. Upload the **contents** of the extracted folder to the repository (keep the folder structure).
4. Check the author/course details in the activity files before submission.
5. Review the Activity 1 framework references and confirm exact NICE statement wording against the official catalogue if your instructor requires verbatim KST identifiers or statements.

## Author

- **Student:** Abdullah Badr
- **Program:** Cybersecurity
- **Institution:** Egyptian Russian University
- **Course:** Digital Forensics

## Academic integrity and scope

This portfolio distinguishes research, laboratory design, synthetic-data execution, and real-world forensic examination. No real endpoint or disk image was acquired or examined, and no Autopsy or FTK Imager examination is claimed. Do not present the synthetic simulation as a real-device investigation. If a genuine forensic image is examined later, add its authorized source, dataset identifier, hashes, tool versions, screenshots/logs, actual findings, and validation evidence.
