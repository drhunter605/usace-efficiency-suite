# Thursday Morning Launch Guide — `JI-FEM` & `JI-SAFETY` (Pittsburgh District / LRP)

Zero installs, zero admin rights, zero ATO, zero API keys required. Both tools work 100% offline in Microsoft Edge and can be pinned inside Microsoft Teams.

---

## Step 1 — Download Both Files on Your GFE Laptop (1 Minute)
Open your GitHub repo in Edge:
- **Repo:** `https://github.com/drhunter605/usace-efficiency-suite`

Download these two single files (open each file → click **Download raw file**):
1. **`ji_fem/ji_fem.html`** — Maintenance Command Overlay (FEM + CEFMS + 38-Facility Map + Combined Briefing Packet)
2. **`ji_safety/ji_safety.html`** — 60-Sec `ENG Form 6206` AHA Auto-Builder + LOTO Board + Training Cert Radar + Near-Miss Log

---

## Step 2 — Test `JI-SAFETY` First (2 Minutes — Works 100% Standalone!)
1. Double-click **`ji_safety.html`** in Edge.
2. Pick a Lock/Dam or Flood-Control Reservoir in the **3-step scope selector** at the top.
3. Pick a Job Template (e.g., *Motor or Equipment Maintenance* or *Miter Gate Hydraulic Repair*), toggle any Hazard Points, and click **`🖨️ Print / Save Official PDF`** (or **`📄 Download Word (.doc)`**).
4. Optional: Click **`✨ GenAI.mil Assistant`** → test **`🔊 Read Aloud`** (native Edge voice) and **`Copy Prompt & Open GenAI.mil ↗`**.
5. Optional: On the **LOTO & Training Radar** tab, click **`CSV Template`** to see the 4-column format for uploading your real crew cert list.

---

## Step 3 — Test `JI-FEM` With Real FEM Data (3 Minutes)
1. Double-click **`ji_fem.html`** in Edge — verify the dark command board and **`🗺️ District Map (38)`** load cleanly with the LRP sample data.
2. Export a real **Work Order Tracking CSV** from FEM (Maximo) *(and optionally a CEFMS PR&C CSV)*.
3. In `JI-FEM`, click **`📂 Load FEM / CEFMS CSV`** (top right) → pick your CSV → check the **Column Auto-Mapper** dropdowns → click **Apply Live Data**.
   - *Note:* Your original CSVs are never altered or uploaded anywhere.
   - *Tip:* If your real FEM export uses numeric location codes (like `LRP-01`) instead of names like `Emsworth`, jot down just the `code → lock/dam name` mapping (no sensitive data) and we can add them to `aliases` in 30 seconds so every ticket snaps onto the 38-facility map automatically!
4. Test **`📋 Lockmaster Reports`** → **`🖨️ Print / Save Official PDF`** and **`📄 Download Word (.doc)`**.

---

## Step 4 — Pin Inside Microsoft Teams (3 Minutes)
1. Rename a copy of each file:
   - `ji_fem.html` → **`ji_fem.aspx`**
   - `ji_safety.html` → **`ji_safety.aspx`**
2. Upload both `.aspx` files to a private/test Teams channel's **Files** tab (SharePoint).
3. Click the file in Teams:
   - **If it opens and renders in-browser:** Click **`+` (Add a tab) → Website / SharePoint** and pin both as live tabs!
   - **If SharePoint downloads the file instead:** Custom Scripts are disabled on that SharePoint site — keep the `.html` files in the Teams **Files** folder (or shared drive) and have staff double-click them in Edge (100% identical experience).

---

## Step 5 — Optional Hands-Free Daily Auto-Feed for `JI-FEM` (5 Minutes, Do Once)
1. In **FEM (Maximo)** → *Work Order Tracking* → *Run Reports → Schedule* → **Daily 06:00**, Format: **CSV**, Email to a **shared Operations mailbox** or your **Teams Channel's built-in email address** (`...` next to channel name → *Get email address*).
2. In **Power Automate (M365 IL5)** → use template *"When a new email arrives with attachment"* → Action: *SharePoint: Create File* in the same Teams `Files` folder as **`ji_fem.aspx`**, named **`fem_latest.csv`** (*Overwrite = Yes*).
3. Every morning at 06:00 the CSV refreshes automatically — `JI-FEM` loads `./fem_latest.csv` on open with zero manual effort!

---

## Step 6 — Optional `GenAI.mil` Live API Hookup (Whenever You Generate Your Key)
- **You do NOT need a key to use either app** — both work 100% standalone.
- If/when your command issues an IL5 `GenAI.mil` API key, click **`✨ GenAI.mil Assistant`** → expand **`⚙️ Optional: Connect Direct DoD / GenAI.mil IL5 API Endpoint (POST)`** → paste your Endpoint URL + Key → click **Save Local Config** (stored *only* in your local browser, never in GitHub).
