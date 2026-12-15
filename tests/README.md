# DeID regression tests

All test data here is **fictional**. No real student, applicant or staff data may ever be added to this folder.

## Run

```
python3 tests/make_fixtures.py                 # (re)build tests/fixtures/
python3 build_offline.py                       # or any OCR-embedded offline build
python3 tests/run_tests.py DeID_offline.html
```

The runner prints only check IDs and pass/fail, never document text.

## What the corpus covers

| File | Covers |
|---|---|
| s1_diploma_scan.pdf | scanned page, OCR; misread Chinese name; ROC birth date in Chinese numerals |
| s2_employment_scan.pdf | scanned; "出生日期 民國" with OCR digit error; English name with extra letter; passport no. |
| s3_resume_scan.pdf | scanned; swapped letters; word split by OCR; e-mail holding name + YYMMDD; phone; English DOB |
| s4_recommendation_scan.pdf | scanned; 4-character name before 老師; unregistered signer after 此致／敬禮 with blank lines |
| t1_autobiography.docx | text layer; 我叫 + bracketed name; simplified characters; Vietnamese sub-province address; 我是 + unregistered Latin name; ID, phone, e-mail; guard words; prompt-injection line |
| t2_studyplan_text.pdf | text-layer PDF; Applicant: …; closing signature |
| p1_long_strings.docx | 30,000-character token and 20,000 digits (regex backtracking / freeze guard) |

## Release checklist (every version, before saying "done")

1. **Function**: the new feature's own tests pass.
2. **Regression**: `run_tests.py` → `RESULT: ALL PASS`.
3. **Security scan**: CSP unchanged or tighter; new code has no `fetch`, `XMLHttpRequest`, `eval`, `new Function`, `innerHTML`, navigation or storage of document data; anything loaded from outside the page is verified **before** it runs.
4. **Worst-case speed**: new regular expressions tested on 20,000+ character inputs with no match.
5. Leak checks print counts only, never raw context.
