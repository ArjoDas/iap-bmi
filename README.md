# IAP BMI Classification

A small web page for classifying BMI in Indian children aged 5–18 using the
IAP 2015 growth charts. Pick gender and age to see the cut-off scale
(Underweight / Normal / Overweight / Obese), and optionally enter a BMI to get
its classification.

Below the calculator, a separate static scale shows the adult cut-offs from
the Indian consensus guidelines (Misra et al., J Assoc Physicians India
2009;57:163–70): Underweight below 18.5, Normal 18.5–22.9, Overweight
23.0–24.9, Obese 25.0 and above. It is for reference only and is not used in
the children's classification.

**Live:** https://arjodas.github.io/iap-bmi/

It runs entirely in the browser: no server, no data sent anywhere. It can be
installed as an app (PWA) and works offline after the first visit.

- **Android / Chrome:** ⋮ menu → *Install app*
- **iPhone / Safari:** Share → *Add to Home Screen*

## Source

Cut-offs are from Khadilkar et al., *Revised IAP growth charts for height,
weight and body mass index for 5- to 18-year-old Indian children*, Indian
Pediatrics 2015;52:47–55 (Table VI boys, Table VII girls).

| BMI | Category |
|---|---|
| below the 3rd percentile | Underweight |
| 3rd percentile to below the adult-equivalent 23 line | Normal |
| adult-equivalent 23 to below 27 | Overweight |
| adult-equivalent 27 and above | Obese |

Tables are given every half year; ages in between are linearly interpolated.

## Repository layout

| Path | What it is |
|---|---|
| `iap-bmi-web/public/` | The website: `index.html` holds all the logic and layout, plus the PWA manifest, service worker and icons |
| `iap-bmi-web/` | Scripts to serve the page on a Raspberry Pi over the local network (see its README) |
| `iap-bmi-web/archive/` | The original Python implementation, kept for reference |
| `iap-bmi/` | Snapshot of the copy deployed on the Pi |
| `iap_bmi.py` | Original Python implementation |

## Deploying

Pushing changes under `iap-bmi-web/public/` to `main` publishes them to GitHub
Pages automatically (`.github/workflows/pages.yml`). Visitors get the new
version the next time they open the page online.

To try it locally:

```sh
cd iap-bmi-web/public && python3 -m http.server 8000
# open http://localhost:8000/
```

*This is a reference tool, not a substitute for clinical judgement.*
