# Sheets One-Cell Reconcile Rollup

[![Make.fun bounty](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/repo/duyplus2022/sheets-one-cell-reconcile-rollup)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Make.fun submission](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/submission/duyplus2022/sheets-one-cell-reconcile-rollup)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Make.fun build](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/build/duyplus2022/sheets-one-cell-reconcile-rollup)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the Make.fun bounty [One spreadsheet formula that saves an hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

## What it is

One Google Sheets formula pasted in cell `D2` that cleans a messy export in
`A2:B1000` (Vendor | Amount): it skips blank rows, trims and PROPER-cases
vendor names, converts text amounts such as `$1,200`, `-$50.50`, and `TBD`
(unparsable text counts as 0) into numbers, sums per unique vendor, and sorts
totals high to low — no helper columns, no fill-down, no pivot rebuild. The
entry text includes a worked example (Acme = 1500, Beta = 399.5) and a short
troubleshooting checklist.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It reads the
`MAKEFUN_OUTPUT_DIR` environment variable (default `/output`) and writes the
entry text to `<dir>/entry.txt` as UTF-8 with LF line endings. Running it
twice produces byte-identical output, and it prints nothing to stdout or
stderr.

To use a different output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
