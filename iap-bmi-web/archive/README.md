# Archive (2026-12-09): reference only, not used

- `iap_bmi_2026-12-09.py`: the original Python implementation of the IAP 2015
  BMI classification.
- `server_2026-12-09.py`: the first version of this web app, which rendered
  pages server-side using the module above.

The app is now frontend-only. The single source of truth is the
`<script id="iap-logic">` block in `../public/index.html`. When it was ported on
2026-12-09, the JS was checked against `iap_bmi_2026-12-09.py` for every gender,
age 5-18 in 0.05-year steps and a range of BMIs (including exact boundary values),
and gave identical cut-offs and classifications.

These files are not kept in sync with the app. Do not edit them.
