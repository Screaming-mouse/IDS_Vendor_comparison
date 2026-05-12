# IDS Vendor Comparison — Interactive Scorecard

Browser-based interactive comparison of IDS vendors evaluated against NERC CIP-015 requirements. Click any reference badge in the comparison tables to open a side panel showing the criterion definition and each vendor's questionnaire response.

---

## Quick Start

```
docker compose up
```

Open **http://localhost:8765** in a browser.

To stop:

```
docker compose down
```

---

## Operation

### Page layout

- **Vendor selector** (top of page) — checkboxes to show or hide vendor response cards. Unchecking a vendor removes their cards from any open panel without closing it.
- **Sections 1–13** — comparison tables covering passive monitoring, protocol support, PRP handling, baselining, forensics, compliance, air-gap operation, HA, support, cost, and expanded scope.
- **Section 14** — summary scorecard with per-category winner.
- **Section 15** — recommendation and pre-PoC action items.

### Reference badges

Every row in the comparison tables has a **Criteria / Q Ref** column containing colored clickable badges:

| Color | Prefix | Meaning |
|---|---|---|
| Blue | S# | Success criterion (T1 = pass/fail gate, T2 = scored) |
| Red | F# | Failure criterion (automatic disqualifier) |
| Green | U# | Usage criterion (operational fit) |
| Orange | Q# | Questionnaire question number (section.question) |
| Purple | CIP | NERC CIP-015 standards reference |
| Teal | Key Question | Pre-PoC vendor kickoff question |

Click any badge to open the side panel:

- **S/F/U badge** — shows the criterion title, tier, and test description at the top; below that, each vendor's questionnaire answer(s) for the questions linked to that criterion in the comparison tables.
- **Q badge** — shows the full question text at the top; below that, each vendor's verbatim answer to that question.
- **CIP / Key Question badge** — shows the standards or pre-PoC question definition.

Close the panel with the **×** button, the **Escape** key, or by clicking outside the panel.

---

## Adding a New Vendor

1. Create a JSON file in the `vendors/` folder following this schema:

```json
{
  "id": "nozomi",
  "name": "Nozomi Networks Guardian",
  "color": "#6a1b9a",
  "responses": {
    "1.1": "Vendor answer to question 1.1...",
    "1.2": "Vendor answer to question 1.2...",
    "1.7": "Vendor answer to question 1.7...",
    "2.5": "Vendor answer to question 2.5..."
  }
}
```

2. Refresh the browser — no container restart needed.

The new vendor appears in the selector checkboxes and their response cards appear in the panel when any Q-ref badge is clicked. They do not need a column in the comparison tables to appear in the panel.

**Field notes:**
- `id` — lowercase, no spaces, used internally
- `color` — any CSS color string; used for the vendor card header and selector dot
- `responses` — keys are question numbers matching the questionnaire sections (e.g. `"1.7"`, `"2.15"`); omit questions that were not answered — the panel will show "No response recorded"

---

## File Structure

```
CIP15 Questionaire/
├── README.md               This file
├── Dockerfile              python:3.12-slim image running server.py
├── docker-compose.yml      Port 8765, mounts . as /app
├── server.py               Static file server + /api/vendors endpoint
├── index.html              Interactive comparison page
├── ref_data.json           Criterion definitions (S/F/U) and question text
└── vendors/
    ├── forescout.json      Forescout eyeInspect responses (all 35 questions)
    ├── tenable.json        Tenable OT Security responses (all 35 questions)
    └── [vendor].json       Drop additional vendors here
```

---

## Docker Commands

| Command | Description |
|---|---|
| `docker compose up` | Start in foreground (logs to terminal) |
| `docker compose up -d` | Start in background (detached) |
| `docker compose down` | Stop and remove the container |
| `docker compose restart` | Restart the container |
| `docker compose logs -f` | Tail logs when running detached |
| `docker compose build` | Rebuild the image (needed only if Dockerfile or server.py changes) |

The container uses a volume mount — edits to any file in the folder (including dropping in new vendor JSON files) take effect on the next browser refresh without rebuilding or restarting the container.

---

## Source Documents

| File | Description |
|---|---|
| `Vendor_Comparison_v3.md` | Narrative comparison document this page is based on |
| `IDS_PoC_Success_Criteria.md` | Full S/F/U criteria definitions and test scenarios |
| `Questionaire answered Forescout.md` | Forescout questionnaire source |
| `Questionaire answered Tenable OT.md` | Tenable OT questionnaire source |
