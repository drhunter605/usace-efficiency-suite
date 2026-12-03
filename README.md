# USACE Efficiency Suite (Zero-ATO Single-File Tools — Pittsburgh District / LRP)

Self-contained, read-only, single-file HTML/JS tools designed to run **100% offline** in Microsoft Edge or inside Microsoft Teams SharePoint (rename `.html` → `.aspx`) with zero installs, zero external CDNs, and zero ATO required.

> **Going Live Thursday?** Follow the step-by-step **[THURSDAY_QUICKSTART.md](./THURSDAY_QUICKSTART.md)**.

## Tools Included

0. **`ji_hub.html` — USACE LRP Command Hub (Unified Teams Switcher)**
   - Single-tab dark command wrapper that switches seamlessly between **JI-FEM**, **JI-SAFETY**, and **District Helper** while keeping each tool's loaded CSV / form state alive in memory.
   - Auto-detects `.aspx` (SharePoint/Teams) vs. `.html` (local Edge) in either subfolder or flat-folder layouts, and includes a **`⚙️ Channel URLs`** setting to link directly to your standalone Teams channels (Single Source of Truth).

1. **`ji_fem/ji_fem.html` — JI-FEM Maintenance Command Overlay**
   - JIDAM-inspired dark tactical UI for **USACE FEM (IBM Maximo)** + **CEFMS PR&Cs**.
   - **3-Step Cascading Scope Bar:** `All Assets Overview (38)` / `All Locks & Dams (22)` / `All Flood Control (16)` → River/Basin → Specific Facility.
   - **Interactive LRP District Schematic Map** with all 22 Navigation Locks & Dams + all 16 Flood-Control Reservoirs hardcoded offline.
   - **4 Command Lenses:** Command Briefing, Shop Floor (Part-to-Wrench tracker + 10-sec update copier), Lockmaster / OPM, and FEM Coordinator (Data Hygiene Score + Cleanup CSV).
   - **1-Click Combined Briefing Packet:** Print / Save Official PDF, Download editable Microsoft Word (`.doc`), or copy text.
   - **Optional `✨ GenAI.mil Assistant` + `🔊 Read Aloud` Voice** (zero dependency — works Day 1 without a key, ready for local IL5 POST API key later).

2. **`ji_safety/ji_safety.html` — JI-SAFETY (`EM 385-1-1` & `ENG FORM 6206`)**
   - **60-Sec `ENG FORM 6206 (AUG 2023)` AHA Auto-Builder:** Pick LRP facility + Job Template + toggle Hazard Points → live official preview (RAC Matrix, LOTO/ENG 1927, EM 385-1-1 controls, ANSI PPE, Approval Authority, Employee Sign-Off Sheet) → **Print / Save Official PDF** or **Download Editable Word (`.doc`)**.
   - **Safety Command Overview** across all 38 LRP facilities, **Active LOTO (`ENG Form 1927`) Shift Handoff**, **Crew Training & Cert Expiry Radar** (with CSV template + auto-save), **10-Sec Near-Miss Log (`ER 385-1-40`)**, and **Optional `✨ GenAI.mil Assistant` + `🔊 Read Aloud`**.

3. **`hub4_district_utility/hub4_utility.html` — District Helper (Spreadsheet Combiner)**
   - Universal CSV Joiner that auto-matches messy USACE IDs (dashes, spaces, leading zeros) without altering original files.
