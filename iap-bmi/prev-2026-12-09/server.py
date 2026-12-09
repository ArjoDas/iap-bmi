"""
Tiny web front-end for iap_bmi.py (standard library only).

Run:  python3 server.py [port]      (default port 8090)
Open: http://<pi-address>:<port>/
"""

import sys
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from iap_bmi import classify_bmi, cutoffs_for

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>IAP BMI Classification</title>
<style>
  body {{ font-family: sans-serif; max-width: 420px; margin: 2em auto; padding: 0 1em; }}
  label {{ display: block; margin-top: 1em; }}
  input, select {{ font-size: 1em; padding: 4px; width: 100%; box-sizing: border-box; }}
  button {{ margin-top: 1.2em; font-size: 1em; padding: 6px 16px; }}
  .result {{ margin-top: 1.5em; padding: 1em; border: 1px solid #999; }}
  .error {{ color: #b00; }}
  table {{ border-collapse: collapse; margin-top: .5em; }}
  td {{ padding: 2px 10px 2px 0; }}
</style>
</head>
<body>
<h1>IAP BMI Classification</h1>
<p>IAP 2015 charts, Indian children aged 5&ndash;18.</p>
<form method="get" action="/">
  <label>Gender
    <select name="gender">
      <option value="M"{sel_m}>Male</option>
      <option value="F"{sel_f}>Female</option>
    </select>
  </label>
  <label>Age (years, 5&ndash;18, decimals allowed e.g. 9.5)
    <input name="age" type="number" step="any" min="5" max="18" required value="{age}">
  </label>
  <label>BMI (kg/m&sup2;)
    <input name="bmi" type="number" step="any" min="1" required value="{bmi}">
  </label>
  <button type="submit">Classify</button>
</form>
{result}
</body>
</html>
"""

RESULT = """<div class="result">
  <strong>Classification: {label}</strong>
  <table>
    <tr><td>Underweight below</td><td>{p3}</td></tr>
    <tr><td>Overweight from</td><td>{ae23}</td></tr>
    <tr><td>Obese from</td><td>{ae27}</td></tr>
  </table>
</div>"""


def render(params):
    gender = params.get("gender", "M")
    age = params.get("age", "")
    bmi = params.get("bmi", "")
    result = ""
    if age and bmi:
        try:
            age_f, bmi_f = float(age), float(bmi)
            label = classify_bmi(bmi_f, gender, age_f)
            c = cutoffs_for(age_f, gender)
            result = RESULT.format(label=escape(label), **c)
        except ValueError as e:
            result = f'<div class="result error">{escape(str(e))}</div>'
    return PAGE.format(
        sel_m=" selected" if gender != "F" else "",
        sel_f=" selected" if gender == "F" else "",
        age=escape(age),
        bmi=escape(bmi),
        result=result,
    )


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/":
            self.send_error(404)
            return
        params = {k: v[0] for k, v in parse_qs(url.query).items()}
        body = render(params).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8090
    print(f"Serving on http://0.0.0.0:{port}/", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
