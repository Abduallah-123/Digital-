# Windows Artifacts Analysis – Lab Report

## Case information
- Case ID: DF-WIN-SIM-001
- Analysis dataset: Windows artifact records (CSV/JSON)
- Scenario: Review of workbook activity and removable-device records

## Evidence integrity
- SHA-256 original: `09650486a76bfc352c9745faa5fa0bedcf5ba1091ee33d150c6a2c51be54d368`
- SHA-256 working copy: `09650486a76bfc352c9745faa5fa0bedcf5ba1091ee33d150c6a2c51be54d368`
- Hash comparison: **PASS**

## Analysis results
- Timeline events: 9
- Target shortcut references: 1
- USB records: 1
- Time interval between shortcut-reference and USB records: 6 minutes

## Findings
- `Project_Orion.xlsx` has a recorded modification time of 09:42 UTC.
- A shortcut-reference record is timestamped 09:44 UTC.
- A USB first-seen record is timestamped 09:50 UTC.
- The shortcut-reference and USB records are separated by six minutes.

**Interpretation:** The timestamps indicate temporal proximity. Additional corroborating evidence would be required to determine whether the file was transferred to the USB device.

## Verification
- PASS | Original and working-copy SHA-256 values match
- PASS | Timeline contains 9 expected events
- PASS | Target shortcut record identified
- PASS | Six-minute interval calculated correctly
- PASS | Finding interpretation avoids unsupported conclusions

## Conclusion
The examined records establish a sequence of file-related, shortcut-reference, and removable-device events. The timeline and correlation results provide leads for further examination.
