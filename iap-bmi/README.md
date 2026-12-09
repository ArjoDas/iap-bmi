# IAP BMI Classification page

A single web page: pick gender and age to see the IAP 2015 BMI cut-off scale
(Underweight / Normal / Overweight / Obese), optionally enter a BMI to get
the classification. Children aged 5-18.

It is independent of everything else on this Pi: it runs as `pi`, uses
only this folder and port **8090**, and needs no sudo or internet.

## Open it

From any device on the Pi's network:

- http://192.168.50.1:8090/
- http://i2eye-cvwo-pi-02.local:8090/

## Start / stop

```sh
sh ~/iap-bmi/start.sh      # start (safe to run twice)
sh ~/iap-bmi/stop.sh       # stop this page only
```

It does **not** start automatically after the Pi reboots. Run `start.sh` again.

Check it is running:

```sh
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8090/    # 200 = OK
```

## Update the page

All logic and layout is in `public/index.html`. Replace that file and it is
live on the next page load. No restart needed. To avoid serving a
half-copied file, upload to a temporary name and then rename:

```sh
scp index.html pi@i2eye-cvwo-pi-02.local:iap-bmi/public/.index.html.new
ssh pi@i2eye-cvwo-pi-02.local 'mv ~/iap-bmi/public/.index.html.new ~/iap-bmi/public/index.html'
```

## Remove it completely

```sh
sh ~/iap-bmi/remove.sh     # stops it and deletes ~/iap-bmi, nothing else
```

## Files

| File | What it is |
|---|---|
| `public/index.html` | The whole app: cut-off tables, classification logic, page |
| `serve.py` | Plain file server for `public/` (no BMI logic) |
| `start.sh` / `stop.sh` / `remove.sh` | Start, stop, uninstall |
| `server.log` / `server.pid` | Request log and running process ID (created by `start.sh`) |
| `prev-2026-12-09/` | Previous version, kept for rollback. Safe to delete |

## Troubleshooting

- **Page doesn't load:** run `start.sh`, then the `curl` check above. Look in `server.log` for errors.
- **"Address already in use" in `server.log`:** something else took port 8090. Start on another port with `sh start.sh 8095` and use that port in the URL.
- **`.local` address doesn't work on a device:** use http://192.168.50.1:8090/ instead.
- **Roll back to the previous version:**
  `sh ~/iap-bmi/stop.sh && sh ~/iap-bmi/prev-2026-12-09/start.sh`
