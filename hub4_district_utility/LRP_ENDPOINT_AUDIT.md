# Pittsburgh District (LRP) — Systematic Endpoint & Link Verification Checklist

**Purpose:** Before sending **Hub 4 (`hub4_utility.html`)** or any other USACE tool live to Pittsburgh District (LRP) coworkers, use this file to systematically test, verify, and record **every single external link, public API endpoint, and GFE/Teams deployment check** so there are zero 404s or broken links.

---

## 1. Core USACE & Pittsburgh District (LRP) Portals / Public Endpoints

Test each URL in Chrome/Edge (both at home and on GFE) and mark `[x]` once confirmed live.

| Status | Resource | Endpoint / URL | Used By | Notes |
| :---: | :--- | :--- | :--- | :--- |
| [ ] | **USACE Publications Home** | `https://www.publications.usace.army.mil/` | Hub 4 | Main HQ USACE pub repository |
| [ ] | **USACE Engineer Regulations (ER)** | `https://www.publications.usace.army.mil/USACE-Publications/Engineer-Regulations/` | Hub 4 | Collection page for all ERs |
| [ ] | **USACE Engineer Manuals (EM)** | `https://www.publications.usace.army.mil/USACE-Publications/Engineer-Manuals/` | Hub 4 | Collection page for all EMs |
| [ ] | **USACE Engineer Pamphlets (EP)** | `https://www.publications.usace.army.mil/USACE-Publications/Engineer-Pamphlets/` | Hub 4 | Collection page for all EPs |
| [ ] | **WBDG Unified Facilities Criteria (UFC)** | `https://www.wbdg.org/ffc/dod/unified-facilities-criteria-ufc` | Hub 4 | Official home for `UFC 1-300-08` (DD 1354) |
| [ ] | **Pittsburgh District (LRP) Main Site** | `https://www.lrp.usace.army.mil/` | LRP Quick Link | Official District homepage |
| [ ] | **LRP Water Management** | `https://www.lrp.usace.army.mil/Missions/Water-Management/` | JIDAM / LRP | Verify current live path |
| [ ] | **NTNI Notices (LRP District)** | `https://ndc.ops.usace.army.mil/ords/ntni/json_data/notices_by_district/LRP` | JIDAM-NAV | Live JSON feed for LRP lock/nav notices |
| [ ] | **CWMS Data API (CDA)** | `https://cwms-data.usace.army.mil/cwms-data/` | JIDAM-FLOOD | Live USACE reservoir/dam telemetry |
| [ ] | **USGS Cloud OGC Water API** | `https://api.waterdata.usgs.gov/` | JIDAM | Live river stage, flow, water temp |
| [ ] | **NOAA NWPS River Forecasts** | `https://api.water.noaa.gov/nwps/v1/` | JIDAM | 48-hr flood forecast curves |
| [ ] | **Corps Locks (LPMS Public)** | `https://corpslocks.usace.army.mil/lpwb/f` | Hub 3 / JIDAM-NAV | 24-hr lock queues & 30-day rolling exports |

---

## 2. Hub 4 Rulebook Finder — All 33 Publications Audit Table

Right now, Hub 4 routes each card to its **verified official collection page** (plus auto-copies the pub `#` and provides a `Find PDF` lookup) so nothing 404s. If you want **exact direct `.pdf` links** baked into Hub 4, work down this table in Chrome/Edge, paste the confirmed direct PDF URL, and mark `[x]`:

| Done | Pub # | Category | Verified Title | Direct PDF URL (Optional Upgrade) |
| :---: | :--- | :--- | :--- | :--- |
| [ ] | `EM 385-1-1` | Safety | Safety and Health Requirements Manual | *(paste verified PDF URL here)* |
| [ ] | `ER 385-1-40` | Safety | Safety and Occupational Health — Accident Reporting & Investigation | |
| [ ] | `ER 385-1-99` | Safety | USACE Safety and Occupational Health Program | |
| [ ] | `ER 1110-2-1156` | Locks, Dams & Water | Safety of Dams — Policy and Procedures | |
| [ ] | `ER 1130-2-520` | Locks, Dams & Water | Navigation and Dredging Operations and Maintenance Policies | |
| [ ] | `ER 1130-2-530` | Locks, Dams & Water | Flood Control Operations and Maintenance Policies | |
| [ ] | `ER 1110-2-240` | Locks, Dams & Water | Water Control Management | |
| [ ] | `ER 1165-2-216` | Locks, Dams & Water | Policy & Procedural Guidance for Section 408 Alterations | |
| [ ] | `ER 500-1-1` | Locks, Dams & Water | Civil Emergency Management Program | |
| [ ] | `EM 1110-2-1913` | Locks, Dams & Water | Design and Construction of Levees | |
| [ ] | `EM 1110-2-2602` | Locks, Dams & Water | Planning and Design of Navigation Locks | |
| [ ] | `EM 1110-2-1003` | Locks, Dams & Water | Hydrographic Surveying | |
| [ ] | `EM 1110-2-1612` | Locks, Dams & Water | Ice Engineering | |
| [ ] | `ER 1180-1-6` | Construction & Contracting | Construction Quality Management | |
| [ ] | `ER 415-1-10` | Construction & Contracting | Contractor Submittal Procedures | |
| [ ] | `ER 415-1-11` | Construction & Contracting | BCOES Reviews | |
| [ ] | `ER 415-1-15` | Construction & Contracting | Construction Time Extensions for Weather | |
| [ ] | `ER 415-1-17` | Construction & Contracting | Construction Contractor Performance Evaluations (CPARS) | |
| [ ] | `UFC 1-300-08` | Construction & Contracting | Criteria for Transfer and Acceptance of DoD Real Property (DD Form 1354) | |
| [ ] | `EP 415-1-261` | Construction & Contracting | Quality Assurance Representative's Guide | |
| [ ] | `EP 715-1-7` | Construction & Contracting | Architect-Engineer Contracting in USACE | |
| [ ] | `ER 1110-1-12` | Construction & Contracting | Quality Management | |
| [ ] | `ER 5-1-11` | Project Mgmt & Finance | USACE Business Process | |
| [ ] | `ER 37-1-30` | Project Mgmt & Finance | Accounting and Reporting (CEFMS) | |
| [ ] | `ER 1105-2-100` | Project Mgmt & Finance | Planning Guidance Notebook | |
| [ ] | `ER 1110-2-1302` | Project Mgmt & Finance | Civil Works Cost Engineering | |
| [ ] | `ER 11-2-240` | Project Mgmt & Finance | Civil Works Activities — Construction and Design | |
| [ ] | `ER 200-2-2` | Environmental & Regs | Procedures for Implementing NEPA | |
| [ ] | `ER 1130-2-540` | Environmental & Regs | Environmental Stewardship O&M Policies | |
| [ ] | `ER 1145-2-303` | Environmental & Regs | Regulatory Program (Section 404 / Section 10 Permits) | |
| [ ] | `ER 405-1-12` | Real Estate & Rec | Real Estate Handbook | |
| [ ] | `ER 1130-2-550` | Real Estate & Rec | Recreation Operations and Maintenance Policies | |
| [ ] | `ER 1130-2-500` | Real Estate & Rec | Partners and Support (Work Management / FEM Policies) | |

---

## 3. Pittsburgh District (LRP) GFE & MS Teams Pre-Flight Checks

Run these 4 quick checks on your GFE laptop before sharing with coworkers:

- [ ] **Check 1 — Local Edge Test:** Double-click `hub4_utility.html` in Microsoft Edge on GFE. Confirm all 3 tabs load cleanly with zero console errors.
- [ ] **Check 2 — Spreadsheet Combiner Test:** Click **"Try With Sample USACE Files"**, verify 4 matched + 1 unmatched, and click **Download New Combined CSV** → open it in Excel to confirm clean columns.
- [ ] **Check 3 — Teams SharePoint `.aspx` Test:** Rename a copy to `hub4_utility.aspx`, upload to a private/test Teams channel's **Files** tab, and open it.
  - *If it renders in-browser:* You can pin it as a Teams tab for the District!
  - *If SharePoint downloads the file instead:* Custom Script is disabled on that SharePoint site → distribute `hub4_utility.html` via a shared folder/OneDrive link to open in Edge instead.
- [ ] **Check 4 — Real CSV Header Check (For Future Hubs 1–3):** If you later want to build Hub 1, 2, or 3, copy **only the header row (row 1)** — zero real project/financial data — of your LRP exports from CEFMS, P2, RMS, or FEM so we can map them 100% accurately.
