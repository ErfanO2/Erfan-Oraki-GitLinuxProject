# Workflow

In this file, I explain how I worked on the assignment, which tools and commands I used, and how I checked my work.

## 1. My Environment

I did most of the work on my MacBook Air M2 using Terminal and VS Code.

These are the tools I used:

| Part | Tool |
|---|---|
| Operating System | macOS |
| Terminal | Zsh |
| Editor | VS Code |
| Linux Environment | Ubuntu 24.04 (Docker) |
| Python on Mac | Python 3 |
| Python in Docker | Python 3.12 |
| Version Control | Git and GitHub |
| Package Manager | Homebrew |

I used Docker to run Ubuntu for the Linux exercises. I also connected my project folder to the container, so I could work with the same files on both macOS and Ubuntu.

## 2. Linux Commands and Exercises

I started an Ubuntu container with this command:

```bash
docker run -it --rm --name ubuntu-lab -v "$(pwd)":/workspace -w /workspace ubuntu:24.04 bash
```

This gave me a Linux environment to practice commands without making changes to my Mac system.

Here are some of the commands I used:

| Task | Commands |
|---|---|
| System information | `uname -r`, `cat /etc/os-release`, `uptime` |
| Disk and memory | `df -h`, `free -h` |
| Working with files | `pwd`, `ls`, `tree`, `find` |
| Installing packages | `apt update`, `apt install` |
| Python environment | `python3 -m venv`, `source`, `deactivate` |
| Permissions | `ls -l`, `chmod` |
| Archives | `tar -czf`, `tar -tzf` |
| Networking | `ip addr`, `ip route`, `ping`, `traceroute` |
| Process monitoring | `top`, `htop` |

### File Permissions

I practiced changing file and directory permissions with `chmod`.

For example:

```bash
chmod 640 data/events.csv
chmod 750 src
```

I learned that permissions work differently for files and directories.

For files, `x` means that the file can be executed. For directories, it allows a user to enter the directory and access its contents.

I also tested what happens when a user does not have enough permission to access a file or directory.

I saved some of the results in these files:

- `docs/permissions-evidence.txt`
- `docs/linux-session-output.txt`

### Working with Archives

I used `tar` to compress the input data folder:

```bash
tar -czf input-data.tar.gz data/
```

I used this command to check the files inside the archive:

```bash
tar -tzf input-data.tar.gz
```

### Network Commands

I used these commands to check the network:

```bash
ip addr show
ip route
ping -c 4 <gateway>
traceroute example.com
```

I checked the network interfaces, default gateway and connection status.

I also noticed that the network information inside Docker is different from the network information on my Mac. This is because the container has its own network environment.

### A Note About Docker and Linux

Since I was running Ubuntu inside Docker, some commands showed information about the Docker Desktop Linux VM, not a separate Ubuntu machine.

For example, `uname -r`, `uptime` and `free -h` showed information related to the VM.

Also, `hostnamectl` usually needs systemd, which is not normally running inside a regular Docker container.

## 3. Git Practice

I used Git throughout the project to manage my files and keep track of changes.

During the assignment, I practiced:

- Creating and switching branches.
- Adding files to the staging area.
- Making commits.
- Checking changes before committing.
- Merging branches.
- Fixing merge conflicts.
- Working with remote repositories.
- Using Git Stash.
- Practicing `reset`, `revert` and `amend`.

### Branches

I created different branches for different parts of the assignment:

- `main`
- `feature/log-processor`
- `docs/project-guide`
- `feature/docker`
- `fix/assignment-schema`
- `docs/final-documentation`
- `experiment/reset-demo`

I used separate branches to keep different parts of the work organized instead of doing everything directly on `main`.

### Commits

I used different commit types depending on the changes:

- `feat` for new features.
- `fix` for fixing problems.
- `docs` for documentation.
- `chore` for other changes.

For example:

```bash
git add .
git commit -m "feat: add log processor"
```

### Git Diff and Git Show

I used these commands to check my changes and previous commits:

```bash
git diff
git diff --staged
git show <commit>
git log --oneline --graph --all
```

One thing I learned was the difference between `git diff` and `git diff --staged`.

`git diff` shows changes that have not been added to the staging area yet. `git diff --staged` shows changes that are ready for the next commit.

### Merge and Merge Conflict

I practiced normal merges and merge conflicts.

For a fast-forward merge, I used:

```bash
git merge --ff-only
```

I also created a merge conflict by changing the same line in `README.md` on two different branches.

Git could not merge the changes automatically. I opened the file, checked the conflicting parts and decided which changes to keep.

After fixing the conflict, I added the file and committed the result.

This was one of the more challenging parts of the Git exercises because I had to understand the changes on both branches before fixing the conflict.

### Git Stash

I also practiced saving unfinished changes temporarily:

```bash
git stash push -m "temporary changes"
git stash list
git stash show -p
git stash pop
```

I checked that my working tree was clean after using Stash. Then I switched branches and restored the changes later.

### Reset, Revert and Amend

I practiced these commands on a separate branch called `experiment/reset-demo`, so I would not accidentally change the main project.

| Command | What I learned |
|---|---|
| `git reset --soft` | Moves HEAD but keeps changes staged |
| `git reset --mixed` | Moves HEAD and unstages changes |
| `git reset --hard` | Removes local changes |
| `git revert` | Creates a new commit to undo an older commit |
| `git commit --amend` | Changes the last commit |

I also noticed that when I use `git commit --amend`, the commit hash changes because Git creates a new commit.

### Remote Repositories and Forks

I worked with GitHub using SSH.

I practiced these commands:

- `git fetch` to get changes from a remote repository.
- `git pull` to get and merge remote changes.
- `git push` to send my local commits to GitHub.

I also practiced working with local and remote branches.

For the fork and upstream exercise, I used `octocat/Spoon-Knife`.

I learned the difference between `origin` and `upstream`:

- `origin` points to my own repository.
- `upstream` points to the original repository.

I saved the related command outputs in `docs/fork-upstream-evidence.txt`.

### GitHub Authentication

I set up SSH authentication using an Ed25519 key.

I created a key pair, added the public key to my GitHub account and tested the connection.

I also learned that the private key must stay on my own computer and should never be uploaded to GitHub.

I added sensitive files such as `.env`, private keys and the Python virtual environment to `.gitignore`.

### GitHub Pull Requests

I used Pull Requests to merge my changes into `main`.

I created PRs for different parts of the project, including Docker, schema fixes and documentation.

Since this was an individual assignment, I did not add other collaborators.

## 4. Python Log Processing

For this part, I wrote a Python script to process log data from a CSV file.

The main file is:

```text
src/process_logs.py
```

I separated the code into different functions to make it easier to read:

- `validate_row` checks if a row is valid.
- `iter_events` reads the input data.
- `summarize` calculates the results.
- `write_summary` saves the results in a CSV file.

The script reads the input file, checks each row and skips invalid rows.

For valid rows, it calculates:

- Total events for each service.
- Number of error events.
- Average processing duration.

I also tested the script with missing, empty and invalid input files to see how it handles errors.

I saved the related outputs in `docs/error-handling-output.txt`.

## 5. Docker

After testing the Python script, I created a Docker image to run it inside a container.

I used `python:3.12-slim` as the base image.

The Dockerfile copies the source code and input data, creates the output folder and runs the Python script.

### Building the Image

```bash
docker build -t log-processor:1.0 .
```

### Running the Container

```bash
docker run --name pipeline-run -v "$(pwd)/output:/app/output" log-processor:1.0
```

I used a bind mount to connect the output folder inside the container to the output folder on my Mac.

This means the generated CSV file stays on my Mac even after the container stops.

### Docker Commands I Practiced

| Command | What it does |
|---|---|
| `docker images` | Shows available images |
| `docker ps -a` | Shows running and stopped containers |
| `docker logs <container>` | Shows container logs |
| `docker inspect <container>` | Shows detailed information about a container |

After running the container, I checked the logs and the generated CSV file to make sure everything worked correctly.

## 6. Testing the Project

I checked the results instead of just assuming that everything was working.

I compared the generated output with the expected results and also tested different input files.

Some of the things I checked were:

- Whether valid rows were processed correctly.
- Whether invalid rows were skipped.
- Whether the summary CSV file was created.
- Whether the output was saved in the correct folder.
- Whether the Docker container ran successfully.

I saved the command outputs and test results in the `docs` folder.

## 7. Overall Workflow

This is the order I followed during the assignment:

1. Set up the project and working environment.
2. Practiced Linux commands inside an Ubuntu container.
3. Worked with Git branches, commits and remote repositories.
4. Practiced merging branches and fixing conflicts.
5. Wrote the Python script to process log data.
6. Tested the script with different input files.
7. Created the Dockerfile and built the image.
8. Ran the container and checked the output.
9. Updated the documentation and pushed the final changes to GitHub.

I did not create an automated CI/CD pipeline. All tests and Docker commands were run manually.

## 8. Files and Evidence

I saved some of the command outputs and test results in the `docs` folder:

- `linux-session-output.txt`
- `permissions-evidence.txt`
- `docker-session-output.txt`
- `error-handling-output.txt`
- `git-evidence.txt`
- `fork-upstream-evidence.txt`

These files contain the results of the exercises and show some of the work I did during the assignment.
