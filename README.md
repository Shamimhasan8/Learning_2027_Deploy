# Learning 2027

[Publish with GitHub Pages](DEPLOY.md) / [Desktop XLSM](docs/Learning_2027.xlsm) / [Standard XLSX](docs/Learning_2027.xlsx)

A year of applied study alongside a separate AI specialization. Start on Saturday 2 January and finish on Thursday 30 December. Leave all Fridays free. Six 90-minute sessions each week give 468 planned hours.

**[Open the first lesson](weeks/W01.md)** / [All 52 weeks](calendar.md) / [Tests and final case](assessments.md) / [Reading list](sources.md) / [Optional lessons](optional.md)

Download [the workbook](Learning_2027.xlsx) and keep a private copy outside this repository. The workbook is the tracker. GitHub Markdown is the reading edition. Neither needs a website, account integration or database. They do not sync. Use the session ID in both places.

## First Saturday

1. In Plan, find the first unfinished session in C24. Look up W01-D01 in Daily. The date is the planned date.
2. **10 minutes.** Answer Baseline 1 through 4 in Practice without notes. Finish the remaining groups of four on Sunday through Tuesday. In later sessions, recall one idea from each suggested ID before checking. The gaps are one, six and 24 study sessions. Skip vocabulary reserved for a delayed test.
3. **20 minutes.** On Lessons, distinguish recognizing a word from producing its meaning. Cover the example and explain the difference in Bengali, then in English.
4. **25 minutes.** Try W01-D01 Q1. Write why your answer would be evidence. Compare with Answers. If wrong, record the precise mistake and try a different example later.
5. **25 minutes.** Select ten unfamiliar words. Shuffle and split five per method. Keep study time equal. Reread one group. For the other, cover the meaning, retrieve, then check. Predict each score out of five. On Monday use each in a new sentence before looking. Award one point for correct meaning and use. Repeat with fresh words Tuesday to Thursday.
6. **10 minutes.** Record evidence on Daily. Use Retry when an error remains. Use Done when you can explain the idea, attempt the task and record a result or limitation. Plan counts the statuses you select. It does not judge your writing.

## Every following week

Read Daily special instructions first. Keep one essential question and one project as the priority. Optional work can wait. If you fall behind, resume the first unfinished session. Leave Friday open.

On Thursday use Practice IDs such as W01 Quiz 1 through W01 Quiz 5. The fifth asks you to transfer the idea. Record your project evidence on Weeks. Explain one assumption, show the result, name a rival explanation and describe what would change your mind. Retry missed items before considering a topic secure. Hide the example before explaining it again.

| Area | Weeks | Hours | Evidence to keep |
|---|---:|---:|---|
| Mathematics, Probability & Decision Science | 10 | 90 | A forecast scored against a fixed baseline |
| Philosophy, Logic & Systems Thinking | 8 | 72 | An argument with a counterexample and a feedback loop |
| Psychology & Human Behaviour | 8 | 72 | A behavior comparison with an alternative explanation |
| Business, Entrepreneurship & Finance | 8 | 72 | A pilot budget with cash timing and break-even analysis |
| Physics & Scientific Thinking | 6 | 54 | A measured prediction in explicit units |
| Economics, History & Geopolitics | 5 | 45 | A dated market comparison and its limitations |
| Communication, Negotiation & Creativity | 4 | 36 | A revised pitch tested with a listener |
| Neuroscience, Biology & Learning Science | 3 | 27 | A delayed vocabulary comparison |

## Milestones

- [Week 13](weeks/W13.md) examines your study habits. [Week 26](weeks/W26.md) tests a product explanation. [Week 39](weeks/W39.md) asks for a business decision.
- [Week 42](weeks/W42.md) starts the Forecasts log. Write an observable yes/no event, probability, deadline and source. Score only resolved events. An 80% forecast costs 0.04 for yes and 0.64 for no. Compare the mean with 0.25 for a constant 50% forecast on identical events. Few outcomes cannot establish calibration.
- [Week 49](weeks/W49.md) replaces Tuesday to Thursday drills with five math final problems per day. Use Thursday’s last ten minutes for the quiz. Save absent outcomes as blanks.
- [Week 52](weeks/W52.md) uses the Defense sheet. Read the fictional case on Saturday, then complete the eight prompts. Take four transfer questions per day Monday through Thursday before consulting the key. On Thursday spend 15 practice minutes on transfer and ten on the weekly quiz. Use application time for your defense and written decision. Compare mistakes with the baseline and select three priorities for 2028.

## How the course uses research

[The IES practice guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/1) connects spacing, active retrieval and alternating examples with independent problems. [Roediger and Karpicke](https://pubmed.ncbi.nlm.nih.gov/16507066/) studied delayed retention after testing versus restudy. These findings inform the routine. The 90-minute split, exact review gaps and 80/20 prioritization are planning choices. Choose a shorter review gap when a concept remains fragile. Links are further reading. Simulated cases are exercises.

## Labs and maintenance

The Labs tab has worked comparisons. Predict before scrolling to results. Node.js 22 can run custom inputs locally. From the repository root run

```sh
node lab.cjs
node lab.cjs 6
node lab.cjs 6 fixed=60 manual=10 auto=2 n=8
node lab.cjs 10 data=5,6,6,7,36
python3 tests/check.py
```

Python 3.11+ and Node.js need no extra packages. After editing data/course.json run `python3 build.py`. After changing lab logic run `node examples.cjs > data/examples.json` and rebuild the Markdown. The Excel release is a separate snapshot. Update the corresponding cells before running the checks. Never overwrite a learner’s working copy.

## GitHub handoff

Extract the archive. Open the folder containing this README as the repository root. Include the hidden .github folder for automated checks. Use [the agent brief](GITHUB_PROMPT.md) for a coding assistant. Upload only the blank workbook and teaching files. Keep responses, recordings, and student data private. The checks compare content and selected calculations. They cannot certify every subject claim, external link or spreadsheet client.
