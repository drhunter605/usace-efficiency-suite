# Hub 4 — USACE District Helper (`hub4_utility.html`)

A 100% self-contained, zero-install, zero-ATO browser tool built for any USACE employee.

## What's Inside
1. **Spreadsheet Combiner (No-Headache VLOOKUP):**
   - Drop any two CSV spreadsheets (e.g., CEFMS + P2, RMS + CEFMS, FEM + Purchase Requests).
   - Automatically matches messy IDs (`W912P8-24-C-0012` ↔ `W912P824C0012`, `00412` ↔ `412`) without altering the original text.
   - **Never modifies or overwrites your original files** — everything runs locally in browser memory and exports a brand-new Excel-ready CSV file.
   - Includes a **1-click Sample USACE Files** demo button so coworkers can try it immediately.
2. **Offline USACE Rulebook Finder (ER / EM / EP):**
   - Instant plain-English search across 30+ of the most frequently used USACE regulations, manuals, and pamphlets, with direct 1-click links to `publications.usace.army.mil`.
3. **Built-In Plain-English Guide:**
   - Explains why it's useful, 5 everyday USACE use cases, and how to save any Excel `.xlsx` file as a `.csv` in 10 seconds.

## How to Use at Work (2 Zero-Install Options)

### Option A — Pin Inside a Microsoft Teams Channel (`.aspx`)
1. Download `hub4_utility.html` from GitHub.
2. Rename the file to `hub4_utility.aspx`.
3. Upload it to your MS Teams channel's **Files** tab (SharePoint).
4. Click **+ (Add a tab) → Website / SharePoint** and point it to `hub4_utility.aspx`.

### Option B — Double-Click Locally (Fallback if SharePoint Blocks `.aspx`)
1. Save `hub4_utility.html` to a shared folder or your desktop.
2. Double-click it to open directly in Microsoft Edge or Chrome.
3. Because there are **zero external links, CDNs, or servers**, it runs 100% offline with zero admin rights.
