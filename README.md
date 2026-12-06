# git-linux-data-pipeline

A small, dependency-free Python data pipeline that validates service event logs and
produces a per-service summary report. It was built as a Git / Linux / Docker practice project.

## Problem solved

Services export raw event logs that contain incomplete or malformed rows. This tool reads
`data/events.csv`, discards bad rows, and reports total events, error events and average
latency for every service.

## Prerequisites

- Linux (an Ubuntu 24.04 Docker container was used for the Linux exercises on macOS)
- Python 3.9 or newer (Python 3.12 is used in Docker)
- Git
- Docker (optional, for the container run)

The exact versions used are listed in the "Tool versions used" section at the end.

## Repository structure

```text
git-linux-data-pipeline/
├── data/events.csv                 # sample input: 20 valid and 6 invalid rows
├── src/process_logs.py             # the pipeline
├── output/daily_summary.csv        # generated report
├── docs/
│   ├── workflow.md                 # Linux, Git, Docker and DevOps documentation
│   ├── project-guide.md            # short usage guide (created on a documentation branch)
│   ├── linux-session-output.txt    # raw Linux command outputs
│   ├── linux-observed-values.md    # table of observed system values
│   ├── permissions-evidence.txt    # chmod 640 / 750 evidence
│   ├── docker-session-output.txt   # docker images / ps -a / logs / inspect output
│   ├── error-handling-output.txt   # missing and empty input behavior
│   ├── git-evidence.txt            # merge, conflict, stash, reset, revert, amend evidence
│   └── fork-upstream-evidence.txt  # remotes: origin and upstream
├── Dockerfile
├── .gitignore
└── README.md
```

## Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
deactivate
```

The program only uses the Python standard library, so there is nothing to install.
The `.venv` folder is ignored by Git.

## Run the program

```bash
python3 src/process_logs.py
```

The input path (`data/events.csv`) and the output path (`output/daily_summary.csv`) are
fixed constants resolved relative to the project root, so the command works from any folder.

Behavior:

- Rows with an empty or missing field, or with a `duration_ms` that is not a finite,
  non-negative number, are ignored.
- A missing input file, an empty file, or a file without any valid row stops the program
  with a short error message and exit code 1 (no long traceback, no output file).

## Example input and output

Input (`data/events.csv`, first rows):

```csv
event_time,service,level,duration_ms,status_code
2026-11-20 10:15:00,api,INFO,120,200
2026-11-20 10:16:00,worker,ERROR,850,500
2026-11-20 10:17:00,api,WARNING,310,404
```

Console message for the sample file: `Processed 20 valid row(s), skipped 6 invalid row(s).`

Output (`output/daily_summary.csv`): `error_events` counts rows with level `ERROR`;
`avg_duration_ms` is rounded to two decimals.

```csv
service,total_events,error_events,avg_duration_ms
api,6,1,470.83
auth,5,1,424.0
payment,4,1,1155.0
worker,5,2,746.0
```

## Docker: build and run

```bash
docker build -t log-processor:1.0 .
docker run --rm -v "$(pwd)/output:/app/output" log-processor:1.0
cat output/daily_summary.csv
```

The bind mount maps the host `output/` folder to `/app/output` in the container, so the
generated CSV is available on the host. Without `-v`, the file stays inside the container.

## Limitations and future improvements

- Input and output paths are fixed; command-line arguments (`argparse`) would make the tool reusable.
- There are no automated tests or CI workflow; adding `pytest` and GitHub Actions is the next step.
- Only the level `ERROR` counts as an error; status codes are not validated.
- Rows are not grouped by date even though the output is called `daily_summary.csv`.
- The CSV is read row by row (streaming), but very large inputs were not benchmarked.

## Documentation

See `docs/workflow.md` for the Linux command summary, Git workflow (branches, merge,
conflict, stash, reset/revert, amend, remotes), authentication method, system health
check, network explanation and the DevOps cycle.