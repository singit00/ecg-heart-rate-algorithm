
# Git Commands Reference

## Repository Inspection

| Command | Description |
|---|---|
| `git status` | Displays the working tree status. |
| `git status --short` | Displays a compact working tree status. |
| `git log --oneline -5` | Displays the last five commits. |
| `git log --oneline --graph --decorate --all` | Visualizes commit history, branches and tags. |
| `git diff` | Displays unstaged changes. |
| `git diff --stat` | Summarizes unstaged changes. |
| `git diff --cached --stat` | Summarizes staged changes. |
| `git ls-files` | Lists tracked files. |

## Branch Management

| Command | Description |
|---|---|
| `git branch` | Lists local branches. |
| `git branch -a` | Lists local and remote-tracking branches. |
| `git branch -r` | Lists remote-tracking branches. |
| `git branch --show-current` | Displays the current branch. |
| `git branch -vv` | Displays branch and upstream information. |
| `git switch -c <branch>` | Creates and switches to a new branch. |
| `git switch <branch>` | Switches to an existing branch. |
| `git branch --merged main` | Lists local branches merged into main. |
| `git branch --no-merged main` | Lists local branches not merged into main. |
| `git branch -d <branch>` | Safely deletes a local branch. |

## Commit Management

| Command | Description |
|---|---|
| `git add <file>` | Stages a file for the next commit. |
| `git commit -m "message"` | Creates a commit with the staged changes. |
| `git commit --amend` | Modifies the latest commit. |
| `git reset --soft HEAD~1` | Undoes the last commit while keeping changes staged. |

## Remote Management

| Command | Description |
|---|---|
| `git remote -v` | Displays configured remote repositories. |
| `git fetch --prune` | Updates remote references and removes obsolete tracking references. |
| `git push -u origin <branch>` | Pushes a branch and configures upstream tracking. |

## Tag Management

| Command | Description |
|---|---|
| `git tag --list` | Lists available local tags. |
| `git tag -a <tag> -m "message"` | Creates an annotated Git tag. |

## Stash Management

| Command | Description |
|---|---|
| `git stash list` | Lists saved working tree changes. |
| `git stash show --stat "stash@{0}"` | Summarizes changes in the latest stash. |


## Git Ignore Management

| Command | Description |
|---|---|
| `git check-ignore -v <path>` | Displays the ignore rule applied to a path. |
| `git ls-files -ci --exclude-standard` | Lists tracked files matching ignore rules. |
| `git rm --cached <file>` | Stops tracking a file while preserving the local copy. |

## Temporary Quality Gate Verification Branches

| Command | Description |
|---------|-------------|
| `git switch -c <branch>` | Create and switch to a new branch. |
| `git rm <file>` | Remove a tracked file and stage its deletion. |
| `git push -u origin <branch>` | Publish a branch and configure upstream tracking. |
| `git switch <branch>` | Switch to an existing branch. |
| `git push origin --delete <branch>` | Delete a remote branch. |
| `git branch -d <branch>` | Delete a local branch using Git's merge safety checks. |
| `git branch -D <branch>` | Force-delete a local branch without merge safety checks. |
| `git fetch --prune` | Remove obsolete remote-tracking references. |
| `git diff --check` | Check changes for whitespace errors and conflict markers. |

### Quality Gate Verification Strategy

Intentional CI failures are tested on isolated branches.

Experimental branches must never be merged into the
main development branch.

Force deletion is only used when unmerged experimental
changes are intentionally discarded.

