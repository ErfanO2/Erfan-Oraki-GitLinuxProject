# Workflow Documentation

This document records how each part of the assignment was carried out.

## 1. Environment

| Layer | Details |
|---|---|
| Host | macOS (MacBook Air M2), Zsh, VS Code, Homebrew |
| Linux exercises | `ubuntu:24.04` Docker container, project folder bind-mounted at `/workspace` |
| Python | Python 3 on macOS, Python 3.12 in Docker |
| Source control | Git and GitHub over SSH |

Python, Git, GitHub and Docker commands ran in macOS Terminal from the repository root.
Linux commands ran inside the Ubuntu container.

## 2. Linux system administration

Session command:

```bash
docker run -it --rm --name ubuntu-lab -v "$(pwd)":/workspace -w /workspace ubuntu:24.04 bash
```

| Area | Commands | Purpose |
|---|---|---|
| System information | `hostnamectl`, `cat /etc/os-release`, `uname -r`, `df -h`, `free -h`, `uptime` | Host name, OS, kernel, disk, memory, uptime |
| Filesystem | `pwd`, `ls`, `tree`, `find` | Create and inspect the project folder under the home directory |
| Packages | `apt update`, `apt install -y git python3 python3-venv`, `python3 --version`, `git --version` | Install and verify tools |
| Virtual environment | `python3 -m venv .venv`, `source .venv/bin/activate`, `deactivate` | Isolated Python environment |
| Permissions | `ls -l`, `chmod 640 data/events.csv`, `chmod 750 src` | Restrict access |
| Archiving | `tar -czf input-data.tar.gz data/`, `tar -tzf input-data.tar.gz` | Compress and list input data |
| Networking | `ip addr show`, `ip route`, `ping -c 4 <gateway>`, `traceroute example.com` | Interfaces, default route, connectivity |
| Monitoring | `df -h`, `free -h`, `uptime`, `top`, `htop` | System health |

### Permissions: files versus directories

`640` gives the owner read/write, the group read, and others nothing.
`750` gives the owner read/write/execute, the group read/execute, and others nothing.
For a file, `x` means it may be executed. For a directory, `x` means permission to enter it
and reach the files inside, and `r` means permission to list the names. A non-root user was
used to demonstrate denial, because root ignores permission bits. Evidence is in
`docs/permissions-evidence.txt` and `docs/linux-session-output.txt`.

### Container versus host

- `uname -r`, `uptime` and `free -h` describe the Docker Desktop Linux VM that the container
  shares, not a standalone Ubuntu machine.
- `df -h` and `ip addr` describe the container's own filesystem and network namespace.
- `hostnamectl` needs systemd, which a container normally lacks, so it reports an error there.

### macOS versus Linux

| Task | Linux | macOS |
|---|---|---|
| Packages | `apt` | `brew` |
| Memory | `free -h` | `vm_stat`, `top -l 1` |
| Network | `ip addr`, `ip route` | `ifconfig`, `netstat -rn` |
| OS information | `/etc/os-release`, `hostnamectl` | `sw_vers`, `scutil` |

## 3. Network explanation

`ip addr show` lists the interfaces: the loopback `lo` (127.0.0.1) and `eth0`, which has a
private address on the Docker network. `ip route` shows the default route, i.e. the gateway
for all non-local traffic. Pinging the gateway proves local connectivity; pinging
`example.com` proves DNS resolution and Internet reachability; `traceroute example.com`
lists each router hop with its latency. In a container these values describe its virtual
network, not the physical network of the Mac.

## 4. System health

Disk, memory, uptime and process load were checked with `df -h`, `free -h`, `uptime` and
`top`/`htop`. The observed values and raw outputs are in Appendix A and in
`docs/linux-session-output.txt`. Because the session ran in a container, memory and uptime
values reflect the Docker VM.

## 5. Git workflow

- **Areas:** Working Directory → Staging Area (`git add`) → Repository (`git commit`).
- **Commits:** small commits with Conventional Commit messages (`feat`, `fix`, `docs`, `chore`).
- **Branches:** `main`, `feature/log-processor`, `docs/project-guide`, `feature/docker`,
  `fix/assignment-schema`, `docs/final-documentation`; throwaway `experiment/reset-demo`.
- **Stash:** a change was stashed with `git stash push -m`, the working tree was verified clean
  on `main`, and the change was restored with `git stash pop` after switching back
  (`git stash list`, `git stash show -p`).
- **Diff and show:** `git diff` compares the working directory with the index, so it shows
  edits that are not staged. After `git add`, `git diff --staged` shows exactly what the next
  commit contains. `git show <commit>` prints author, date, message and patch of one commit.
  `git log --oneline --graph --all` shows how branches diverged and merged. Real outputs are
  in `docs/git-evidence.txt`.
- **Fast-forward merge:** `feature/log-processor` was merged into `main` with `--ff-only`
  because `main` had not moved since the branch was created.
- **Merge conflict:** the same line of `README.md` was changed differently in `main` and
  `docs/project-guide`. Git stopped at conflict markers; the file was edited by hand,
  staged with `git add README.md` and committed as a merge commit.
- **HEAD:** the pointer to the checked-out commit (normally through a branch). `git status`
  and `git log` show it; `git show <commit-id>` inspects any commit.

| Command | Effect | Use when |
|---|---|---|
| `git reset --soft` | Moves HEAD, keeps index and files | Redo a commit |
| `git reset --mixed` | Moves HEAD, resets index, keeps files | Unstage and rework |
| `git reset --hard` | Moves HEAD, discards changes | Local experiments only |
| `git revert` | Adds a new commit that undoes an older one | Rolling back published history |
| `git commit --amend` | Replaces the last commit (new hash) | Fixing an unpublished commit |

`reset`, `revert` and `amend` were practiced only on `experiment/reset-demo` with a backup branch.
After `--amend` the hash changes because the commit is a new object (its content and message
are part of the hash). Amend was never used on a pushed commit.

### Remotes, fork and upstream

`origin` is my GitHub repository. In a fork, `origin` points to the fork and `upstream` to the
original repository. `git fetch` downloads new commits without touching local branches;
`git pull` is fetch plus merge; `git push` uploads local commits to the tracked remote branch.
A tracking branch links a local branch to its remote counterpart (for example `main` and
`origin/main`) so `git status` and `git pull` know what to compare. A fork of `octocat/Spoon-Knife`
was used for the upstream exercise (`docs/fork-upstream-evidence.txt`).

### Authentication and secrets

GitHub access uses SSH with an ed25519 key protected by a passphrase; only the public key was
added to GitHub. No password, token or private key was typed into a URL, file, screenshot or
commit. `.gitignore` excludes `.env`, `*.pem`, `*.key`, `id_rsa*`, `id_ed25519*` and `.venv/`.

### GitHub settings and collaboration

The repository's default branch is `main`. Work was merged through pull requests from
branches (Docker, schema fix, documentation). This was an individual assignment, so no
collaborator was added.

## 6. Data pipeline

`src/process_logs.py` has separate functions for validation (`validate_row`), reading
(`iter_events`), summary generation (`summarize`) and output (`write_summary`).
A `for` loop walks the rows and `if/else` decides whether a row is valid. Missing, empty or
completely invalid input stops the program with a readable message
(`docs/error-handling-output.txt`).

## 7. Docker

The image is based on `python:3.12-slim`, copies `src/` and `data/`, creates `output/`
and runs the script.

```bash
docker build -t log-processor:1.0 .
docker run --name pipeline-run -v "$(pwd)/output:/app/output" log-processor:1.0
```

The bind mount makes the generated CSV appear in the host's `output/` folder.

| Command | Purpose |
|---|---|
| `docker images` | Lists the images stored locally. |
| `docker ps -a` | Lists all containers, including stopped ones, with their status. |
| `docker logs <container>` | Shows what the container printed to stdout/stderr. |
| `docker inspect <container>` | Shows full configuration (mounts, command, network) as JSON. |

## 8. DevOps cycle of this project

1. **Develop:** I change `src/process_logs.py` on a feature branch in a Linux environment.
2. **Version:** small commits with clear messages; branches are pushed to GitHub.
3. **Review and merge:** a pull request is opened and merged into `main`.
4. **Test:** I run the script on the sample file, check the output against the expected values,
   try missing and empty input files, and compare the Docker output with the committed CSV.
   Automated tests and CI were optional and are listed as a future improvement.
5. **Build:** `docker build` packages the code and sample data into the `log-processor:1.0` image.
6. **Release/run:** the tagged image can run anywhere with `docker run`; deployment automation
   (CD) was not implemented because it was not required.

## Appendices (generated from real command outputs)

See `docs/linux-session-output.txt`, `docs/permissions-evidence.txt`,
`docs/docker-session-output.txt`, `docs/error-handling-output.txt`, `docs/git-evidence.txt`
and `docs/fork-upstream-evidence.txt`.

### Appendix A: Observed Linux values

| Item | Observed value |
|---|---|
| OS | Ubuntu 24.04.5 LTS |
| Kernel (shared with Docker Desktop VM) | 7.0.14-linuxkit |
| Architecture | aarch64 |
| Python | Python 3.12.3 |
| Git | git version 2.43.0 |
| Memory total (VM level) | 3.8Gi |
| Root filesystem size (container) | 224G |
| Container IPv4 | 172.17.0.2/16 |
