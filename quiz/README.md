# Spot-the-Scam Quiz (Module B, Elliott)

Interactive quiz: users judge each message as Scam or Legit, then see the red flags highlighted.

## Files

| File | What it does |
| --- | --- |
| index.html | Page layout: start screen, quiz screen, results screen |
| style.css | Look of the page and the phone frame |
| data.js | Sample questions in the questions.json format |
| script.js | Quiz logic |

## Security notes

- Message text is added with textContent, never innerHTML, so question content can't inject scripts (XSS).
- Links are shown but never clickable.
- Every message is a labelled training simulation using example.com links.
