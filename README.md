# Neurotech tracker (working title: United Neurotech)

Draft. Not published, no remote.

"Phase Lock", a manifesto by Saturnin Pugnet (October 2026), argues that more data and bigger models will let us read the brain without surgery before the decade ends. This page tracks its 37 dated predictions against public numbers and says where the evidence points.

| File | What it holds | Who changes it |
|---|---|---|
| `index.html` | The page. Reads `data.json` | |
| `data.json` | Assumptions, the six number targets with their history, all 37 predictions with readings and sources | Built by `pipeline/build_data.py` |
| `pipeline/build_data.py` | The readings, tests and sources, as plain Python. Edit here, then rebuild | A person, or an agent through a pull request |
| `pipeline/author-predictions.json` | The 37 predictions as the essay's Appendix A lists them (v1.3): claim, year, confidence | Only when the essay changes |

## Run it

```
python3 pipeline/build_data.py pipeline/author-predictions.json data.json
python3 -m http.server 8000      # then open http://localhost:8000
```

## Rules

- Every number has a source link next to it, and is marked when it is a company's own claim.
- Where a prediction is worded too loosely to resolve, the page states the test it applies and says the bar is its own.
- The essay is quoted by prediction and section. It is not hosted here.

Not affiliated with Saturnin Pugnet.
