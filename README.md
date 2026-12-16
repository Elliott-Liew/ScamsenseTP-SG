# ScamSense SG

A web-based scam awareness platform that trains polytechnic students to spot phishing and scam messages by practising on safe, realistic simulations.

Every message is a labelled training simulation. All links use example.com and go nowhere.

**Live site:** https://elliott-liew.github.io/ScamsenseTP-SG/

## Who owns what

Each member edits only their own folders. Changes anywhere else need a pull request reviewed by that folder's owner.

| Folder or file | Owner | Module |
| --- | --- | --- |
| index.html (home page), learn/, shared.css, data/ | Juen | A. Content, Learn Hub and Site |
| backend/templates/admin/, backend/static/admin/ | Juen | A (content manager screens) |
| quiz/ | Elliott | B. Spot-the-Scam Quiz |
| backend/ (everything else) | Marcus | C. Secure Backend and API |
| dashboard/, docs/responses-csv-spec.md | David | D. Insights, Study and Security Testing |
| README.md, .github/, repo settings | Elliott | Repo owner |

shared.css covers only the nav bar, colours and fonts. All other styling stays in each module's own folder.

## How we work

1. Every change goes through a pull request. Nobody commits straight to main.
2. Name branches <module>-<what>, for example quiz-modes or dashboard-charts.
3. One teammate must approve a pull request before it merges.
4. If you code on your laptop, push at the end of every session. Unpushed work is lost if your laptop dies.

## Rules

- Never commit passwords, keys or .env files. Secrets go in Render's environment variables.
- Every scam message is labelled as a simulation and uses example.com links.
- No personal data. Results use anonymous session IDs only (PDPA).
- Fix security findings in your own code only. David finds and retests; owners fix.
