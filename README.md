# BreakCheck

Will yesterday’s client still read tomorrow’s API response?

Replay JSON against a strict Python client. An extra field passes, but a new status can break an older client that only knows active and inactive.

## Try it locally

Use Python 3.9+ with no extra packages.

```sh
git clone https://github.com/Heisamara/breakcheck.git
cd breakcheck
python3 -m unittest -v
echo '{"id":1,"name":"Sam","status":"verified"}' > response.json
python3 breakcheck.py response.json
```

Expect `FAIL 'verified' is not a valid Status`. Change verified to active and rerun for PASS. Exit codes are 0 for accepted, 1 for rejected and 2 for input errors.

### Windows (PowerShell)

Windows PowerShell 5.1 writes redirected output as UTF-16LE by default. Use the full path so PowerShell and Python read and write the same UTF-8 file without a BOM.

```powershell
$json = '{"id":1,"name":"Sam","status":"verified"}'
$path = Join-Path $PWD.Path 'response.json'
[System.IO.File]::WriteAllText($path, $json, (New-Object System.Text.UTF8Encoding $false))
python breakcheck.py "$path"
$LASTEXITCODE
```

Expect `FAIL 'verified' is not a valid Status`, and `$LASTEXITCODE` printed as `1`.

Now change `verified` to `active` and rerun:

```powershell
$json = '{"id":1,"name":"Sam","status":"active"}'
$path = Join-Path $PWD.Path 'response.json'
[System.IO.File]::WriteAllText($path, $json, (New-Object System.Text.UTF8Encoding $false))
python breakcheck.py "$path"
$LASTEXITCODE
```

Expect `PASS`, and `$LASTEXITCODE` printed as `0`.

On Windows the interpreter command is usually `python` (or `py -3`) rather than `python3`.

Use `-` to read one JSON response from standard input. This example prints `PASS`.

```sh
echo '{"id":1,"name":"Sam","status":"active"}' | python3 breakcheck.py -
```

The verdict applies to this example decoder only. OpenAPI comparison and generated SDK adapters are planned.

## Make a first contribution

Add a response to [cases.json](cases.json), build a client in another language or improve the CLI. See [CONTRIBUTING.md](CONTRIBUTING.md) and [open issues](https://github.com/Heisamara/breakcheck/issues).

Maintained by [@Heisamara](https://github.com/Heisamara) · [Apache 2.0](LICENSE)
