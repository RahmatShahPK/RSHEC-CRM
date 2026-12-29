# RSHEC Admissions CRM

![RSHEC](rshec.png)

[Open the interactive dashboard](https://rahmatshahpk.github.io/RSHEC-CRM/)

Select a stage in the doughnut legend or a destination bar to filter applications. Charts show all records and refresh after edits. The table and CSV reflect the combined filters.

A browser-based portfolio project for managing international admissions from enquiry to enrolment. The demo starts with 18 fictional applications across five destinations.

## Try a case

1. Filter follow-ups by **Overdue** and select an applicant name.
2. Check a document, move the application to **Submitted**, add a next step and change the follow-up date.
3. Save, select **Submitted** and export the matching applications to CSV.
4. Use **Reset demo** to discard local changes.

The summary cards count the entire pipeline. Enrolled and closed applications are excluded from follow-ups. Duplicate detection compares applicant, institution, programme, destination and intake after normalising case and whitespace.

## Running locally

Open index.html or run `python -m http.server 8000` in the project directory and visit http://localhost:8000. No build process or third-party frontend dependencies are required.

## Architecture and privacy

HTML, CSS and JavaScript render the interface. Browser localStorage persists edits on one device. CSV export uses the current filters. There is no backend, login, team sync or document upload. The checklist stores completion flags only. Use fictional entries only. Real student records require authenticated access, secure server storage and appropriate privacy controls.

## Smoke test

Install Python and run these commands from the repository directory.

```sh
python -m pip install playwright
python -m playwright install chromium
python test_demo.py
```

Set CHROME_BIN to use an existing Chromium executable. The test exercises record creation, persistence, duplicate detection, filtered export, stage changes, deletion, mobile viewport width and reset.
