# Exhibit Dwell Summary

Summarize observed exhibit dwell times with medians and nearest-rank 90th percentiles.

![Sample run from Exhibit Dwell Summary](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Provide [exhibit name, seconds] pairs. Zero-duration observations are allowed. The 90th percentile is the smallest value at or above the nearest rank.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.

## Report field `secondsByExhibit`

Totals visitor seconds per exhibit, including zero-length stops. Input files can use UTF-8 with or without a byte order mark.
