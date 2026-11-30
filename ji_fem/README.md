# JI-FEM — USACE Maintenance Command Overlay (Pittsburgh District / LRP)

A JIDAM-inspired, zero-ATO, read-only Microsoft Teams / Edge overlay for **USACE FEM (IBM Maximo)** + **CEFMS PR&Cs**.

## What It Does
- **Command Pulse Strip + 4 Role Views** (`Command Briefing`, `Shop Floor`, `Lockmaster / OPM`, `FEM Coordinator`) in JIDAM's dark tactical UI.
- **1-Click Lockmaster & Assistant Lockmaster Reports:** Generates Weekly Maintenance SITREPs, Parts/CEFMS Escalation Lists, FEM Audit Cleanup Reports, and Command Rehab ("Bad Actor") Briefs — filtered to a single lock/dam or the entire District.
- **5-Minute Hands-Free Auto-Feed (No Scraping):** Schedule FEM/Maximo's built-in recurring CSV email report → 1-click Power Automate rule saves it as `fem_latest.csv` in your Teams SharePoint folder → `ji_fem.aspx` auto-loads it every morning.
