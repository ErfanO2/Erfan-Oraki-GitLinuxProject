# Workflow

In this file, I've explained how I worked on the assignment, which commands I used, and how I tested each part.

## 1. My Environment

I did most of the work on my MacBook Air M2 using Terminal and VS Code.

Here is what I used:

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

I used Docker to run Ubuntu for the Linux exercises. I also mounted my project folder into the container so I could access the same files from both macOS and Ubuntu.

## 2. Linux Commands and Exercises

I started an Ubuntu container with this command:

```bash
docker run -it --rm --name ubuntu-lab -v "$(pwd)":/workspace -w /workspace ubuntu:24.04 bash
```

This gave me a Linux environment where I could practice the commands without changing my macOS system.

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

I practiced changing file and directory permissions.

For example:

```bash
chmod 640 data/events.csv
chmod 750 src
```

I learned that permissions work a little differently for files and directories.

For files, `x` means permission to execute the file. For directories, it means permission to enter the directory and access its contents.

I also tested what happens when a user doesn't have enough permission to access a file or directory.

I saved the related outputs in:

- `docs/permissions-evidence.txt`
- `docs/linux-session-output.txt`

### Working with Archives

I used `tar` to compress the input data folder:

```bash
tar -czf input-data.tar.gz data/
```

To check the archive contents:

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

I checked the network interfaces, default gateway and connectivity.

One thing I learned is that the network information inside a Docker container is not exactly the same as the network information on my Mac. The container has its own network namespace.

### A Note About Docker and Linux

Since I was running Ubuntu inside Docker, some commands showed information about the Docker Desktop Linux VM rather than a separate Ubuntu machine.

For example, `uname -r`, `uptime` and `free -h` showed information related to the VM.

Also, `hostnamectl` normally needs systemd, which is usually not running inside a regular Docker container.

## 3. Git Practice

I used Git throughout the project to manage changes and keep track of the work.

Some of the main things I practiced were:

- Creating branches and switching between them.
- Adding files to the staging area.
- Making commits with clear messages.
- Comparing changes before committing.
- Merging branches.
- Resolving merge conflicts.
- Working with remote repositories.
- Using Git Stash.
- Practicing reset, revert and amend.

### Branches

I created several branches for different parts of the assignment:

- `main`
- `feature/log-processor`
- `docs/project-guide`
- `feature/docker`
- `fix/assignment-schema`
- `docs/final-documentation`
- `experiment/reset-demo`

I tried to keep different parts of the work separate instead of making all changes directly on main.

### Commits

I used different commit types depending on what I changed:

- `feat` for new features.
- `fix` for fixing problems.
- `docs` for documentation.
- `chore` for other project changes.

For example:

```bash
git add .
git commit -m "feat: add log processor"
```

### Git Diff and Git Show

I used these commands to understand what was happening before committing:

```bash
git diff
git diff --staged
git show <commit>
git log --oneline --graph --all
```

One important thing I learned was the difference between `git diff` and `git diff --staged`.

The first one shows changes that haven't been staged yet, while the second one shows changes that are already staged for the next commit.

### Merge and Merge Conflict

I practiced both normal merges and merge conflicts.

For the fast-forward merge, I used:

```bash
git merge --ff-only
```

I also created a merge conflict by changing the same line in `README.md` on two different branches.

Git couldn't merge the changes automatically, so I opened the file, checked the conflicting parts and decided which content to keep.

After fixing the file, I staged and committed the result.

This was one of the more challenging parts of the Git exercises because I had to understand what happened on both branches before resolving the conflict.

### Git Stash

I also practiced saving unfinished changes temporarily:

```bash
git stash push -m "temporary changes"
git stash list
git stash show -p
git stash pop
```

I checked that the working tree was clean after saving the changes, switched branches and restored them later.

### Reset, Revert and Amend

I practiced these commands on a separate branch called `experiment/reset-demo` so I wouldn't accidentally damage the main project.

| Command | What I learned |
|---|---|
| `git reset --soft` | Moves HEAD but keeps staged changes |
| `git reset --mixed` | Moves HEAD and unstages changes |
| `git reset --hard` | Removes local changes |
| `git revert` | Creates a new commit to undo an older commit |
| `git commit --amend` | Changes the last commit |

I also noticed that after using `git commit --amend`, the commit hash changes because Git creates a new commit object.

### Remote Repositories and Forks

I worked with GitHub using SSH.

I practiced:

- `git fetch` to download remote changes.
- `git pull` to download and integrate changes.
- `git push` to upload local commits.
- Tracking local branches with remote branches.

I also completed a fork and upstream exercise using `octocat/Spoon-Knife`.

In that exercise, I learned the difference between `origin` and `upstream`:

- `origin` points to my own repository.
- `upstream` points to the original repository.

I saved the related outputs in `docs/fork-upstream-evidence.txt`.

### GitHub Authentication

I configured SSH authentication using an Ed25519 key.

I generated a key pair, added the public key to my GitHub account and tested the connection.

I also learned that the private key should stay on my own machine and should never be uploaded to GitHub.

I added sensitive files such as `.env`, private keys and the Python virtual environment to `.gitignore`.

### GitHub Pull Requests

I used Pull Requests to merge my work into `main`.

I created PRs for different parts of the project, including Docker, schema fixes and documentation.

Since this was an individual assignment, I didn't add any other collaborators.

## 4. Python Log Processing

For this part, I worked on a small Python script to process log data from a CSV file.

The main file is:

```text
src/process_logs.py
```

I tried to keep the code organized by separating different tasks into functions:

- `validate_row` checks whether a row is valid.
- `iter_events` reads the input data.
- `summarize` calculates the results.
- `write_summary` writes the final CSV file.

The script reads the input file, checks each row and skips invalid records.

For valid records, it calculates information such as:

- Total events for each service.
- Number of error events.
- Average processing duration.

I also tested what happens when the input file is missing, empty or contains invalid data.

The related outputs are saved in `docs/error-handling-output.txt`.

## 5. Docker

After testing the Python script, I created a Docker image so I could run the project inside a container.

I used `python:3.12-slim` as the base image.

The Dockerfile copies the required source code and input data, creates the output directory and runs the Python script.

### Building the Image

```bash
docker build -t log-processor:1.0 .
```

### Running the Container

```bash
docker run --name pipeline-run -v "$(pwd)/output:/app/output" log-processor:1.0
```

I used a bind mount to connect the output folder inside the container to the output folder on my Mac.

This way, the generated CSV file stays available on my Mac even after the container stops.

### Docker Commands I Practiced

| Command | What it does |
|---|---|
| `docker images` | Shows available images |
| `docker ps -a` | Shows running and stopped containers |
| `docker logs <container>` | Shows container logs |
| `docker inspect <container>` | Shows detailed container information |

I also checked the generated output to make sure the script was running correctly inside Docker.

## 6. Testing the Project

I didn't just build the Docker image and assume everything was working.

I checked the output and compared it with the expected results.

I also tested invalid input files to see how the script behaved.

Some of the things I checked were:

- Whether valid rows were processed correctly.
- Whether invalid rows were skipped.
- Whether the summary CSV was generated.
- Whether the output was saved in the correct folder.
- Whether the Docker container ran successfully.

I saved the command outputs and test results in the `docs` folder.

## 7. Overall Workflow

This is roughly how I worked through the assignment:

1. Set up the project and my working environment.
2. Practiced Linux commands inside an Ubuntu container.
3. Worked with Git branches, commits and remote repositories.
4. Practiced merging branches and resolving conflicts.
5. Wrote the Python script to process log data.
6. Tested the script with different input files.
7. Created a Dockerfile and built the image.
8. Ran the container and checked the generated output.
9. Updated the documentation and pushed the final changes to GitHub.

I didn't implement an automated CI/CD pipeline. All the testing and Docker commands were run manually as part of the assignment.

## 8. Files and Evidence

I kept some of the command outputs and test results in the `docs` folder:

- `linux-session-output.txt`
- `permissions-evidence.txt`
- `docker-session-output.txt`
- `error-handling-output.txt`
- `git-evidence.txt`
- `fork-upstream-evidence.txt`

These files contain the outputs from the exercises and can be used to check what I did during the project.
