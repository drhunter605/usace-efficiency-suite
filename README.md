# USACE Efficiency Suite (Zero-ATO Single-File Tools — Pittsburgh District / LRP)

Self-contained, read-only, single-file HTML/JS tools designed to run offline in Microsoft Edge or inside Microsoft Teams SharePoint (rename `.html` → `.aspx`) with zero installs, zero external CDNs, and zero ATO required.

## Tools Included

1. **`ji_fem/ji_fem.html` — JI-FEM Maintenance Command Overlay (Flagship)**
   - JIDAM-inspired dark tactical UI for **USACE FEM (IBM Maximo)** + **CEFMS PR&Cs**.
   - **3-Step Cascading Scope Bar:** `All Assets Overview (38)` / `All Locks & Dams (22)` / `All Flood Control (16)` → River/Basin → Specific Facility.
   - **Interactive LRP District Schematic Map** with all 22 Navigation Locks & Dams + all 16 Flood-Control Reservoirs hardcoded offline.
   - **4 Command Lenses:** Command Briefing, Shop Floor (Part-to-Wrench tracker + 10-sec update copier), Lockmaster / OPM, and FEM Coordinator (Data Hygiene Score + Cleanup CSV).
   - **1-Click Combined Briefing Packet:** Print / Save Official PDF, Download editable Microsoft Word (`.doc`), or copy text.

2. **`hub4_district_utility/hub4_utility.html` — District Helper (Spreadsheet Combiner & Rulebook Finder)**
   - Universal CSV Joiner that auto-matches messy USACE IDs (dashes, spaces, leading zeros) without altering original files.
   - Self-healing USACE Rulebook Finder (ER/EM/EP/UFC) + Pittsburgh District local CSV support.

## Quick Thursday Download & Run (GFE)
1. Open `ji_fem/ji_fem.html` on GitHub → click **Download raw file**.
2. Double-click `ji_fem.html` in Edge to run immediately (or rename to `ji_fem.aspx` and upload to a Teams channel's **Files** tab).
3. Click **Load FEM / CEFMS CSV** to drop in your real FEM Work Order export (original files are never altered or uploaded).
