# GIT — COMPLETE NOTES

**Topics:** Git Fundamentals, Workflow, Branching, Merging, Remote Repositories, Inspection and Collaboration.

---

# 1. INTRODUCTION TO GIT

## 1.1 What is Git?

Git is a Distributed Version Control System (DVCS).

Git tracks changes in files. It stores project history. It allows developers to work on different versions of a project.

Git provides these features:

- Track changes in files.
- Save project versions.
- Restore previous versions.
- Create independent development branches.
- Merge changes from different branches.
- Work with other developers.

## 1.2 Git vs GitHub

| Git | GitHub |
| --- | --- |
| A version control system. | A cloud platform for Git repositories. |
| Runs on a local computer. | Stores remote repositories. |
| Tracks project history. | Supports collaboration and code review. |
| Works without an internet connection. | Requires a network connection for remote operations. |

**Important:** Git and GitHub are not the same thing. Git can work without GitHub.

---

# 2. KEY GIT TERMS

| Term | Meaning |
| --- | --- |
| Repository (Repo) | A directory that Git tracks. It contains project files and Git history. |
| Working Directory | The files that you currently view and edit. |
| Staging Area | The area that holds changes for the next commit. |
| Local Repository | The repository and commit history on your computer. |
| Remote Repository | A repository on a remote server, such as GitHub. |
| Commit | A saved snapshot of staged changes. |
| Branch | A pointer to a commit. It represents a line of development. |
| HEAD | A reference to the current commit. It normally points to the current branch. |
| Main | The primary branch in a repository. |
| Feature Branch | A branch for a specific feature or task. |
| Merge | An operation that integrates changes from another branch. |
| Merge Commit | A commit with two or more parents. It records a merge. |
| Remote | A named connection to another repository. |
| Origin | The common default name for the main remote. |
| Upstream | The remote branch that a local branch tracks. |
| Clone | A command that creates a local repository from a remote repository. |
| Fetch | Downloads remote updates and updates remote-tracking references. |
| Pull | Fetches remote updates and integrates them into the current branch. |
| Push | Sends local commits to a remote repository. |
| Conflict | A situation where Git cannot automatically combine changes. |
| Reflog | A local record of changes to HEAD and other references. |

---

![Git वर्कफ़्लो_ कोड से सहयोग तक.png](Git______.png)

![Git शाखाओं और HEAD का दृश्य मार्गदर्शक.png](Git___HEAD___.png)

# 3. THE GIT WORKFLOW

## 3.1 The three main areas

Git uses three main areas to manage changes.

```
       EDIT FILES
            |
            v
+------------------------+
|    WORKING DIRECTORY   |
|                        |
|   Create and modify    |
|        files           |
+------------------------+
            |
            | git add
            v
+------------------------+
|      STAGING AREA      |
|                        |
|  Select changes for    |
|     the next commit    |
+------------------------+
            |
            | git commit
            v
+------------------------+
|   LOCAL REPOSITORY     |
|                        |
|   Save commit history  |
+------------------------+
            |
            | git push
            v
+------------------------+
|   REMOTE REPOSITORY    |
|                        |
|       GitHub           |
+------------------------+
```

## 3.2 Working Directory

The Working Directory contains the project files.

You can create, delete and modify files here.

**When to use:** This is where you write and edit code.

## 3.3 Staging Area

The Staging Area holds selected changes.

You use `git add` to move changes to this area.

**When to use:** Use it when you want to select the changes for your next commit.

## 3.4 Local Repository

The Local Repository stores commits and project history.

You use `git commit` to save staged changes.

**When to use:** Use it when you want to save a version of your project.

## 3.5 Remote Repository

The Remote Repository stores a copy of the project on a remote server.

GitHub is a common remote hosting platform.

**When to use:** Use it to share code and collaborate with other developers.

---

# 4. INITIALISE A GIT REPOSITORY

## 4.1 Create a project

```
mkdir my-project
cd my-project
```

This creates a directory and moves into it.

## 4.2 Initialise Git

```
git init
```

**What happens?**

- Git creates a hidden `.git` directory.
- Git creates the internal repository structure.
- The current directory becomes a Git repository.
- Git can now track changes in the directory.

```
my-project/
|
|-- .git/
|    |-- objects/
|    |-- refs/
|    |-- HEAD
|    |-- config
|
|-- app.py
|-- README.md
```

The `.git` directory stores repository data and configuration.

**When to use:** Use `git init` when you want to start tracking an existing or new project.

## 4.3 Configure your identity

```
git config --global user.name "Your Name"

git config --global user.email "you@example.com"
```

Git uses this information to identify the author of commits.

- `-global` applies the settings to all repositories for your user account.

To configure an identity for only the current repository:

```
git config user.name "Your Name"
git config user.email "you@example.com"
```

Inspect the configuration:

```
git config --list
```

---

# 5. BASIC GIT COMMANDS

## 5.1 Check repository status

```
git status
```

**What happens?**

Git displays:

- The current branch.
- Modified files.
- Untracked files.
- Staged changes.
- Unstaged changes.

Short format:

```
git status -sb
```

**When to use:** Use this command before and after important Git operations.

## 5.2 Add files to staging

Add one file:

```
git add app.py
```

Add all changes in the current directory:

```
git add .
```

Add all changes in the repository:

```
git add -A
```

**What happens?**

Git adds the selected changes to the Staging Area.

**Important:** `git add` does not create a commit. It does not upload files to GitHub.

## 5.3 Commit changes

```
git commit -m "Add initial application"
```

**What happens?**

Git creates a commit from the staged changes.

A commit contains:

- A unique commit ID (hash).
- A commit message.
- Author information.
- A reference to its parent commit or commits.
- A snapshot of the project.

**When to use:** Use it when you have completed a logical unit of work.

Good commit messages:

```
Add login functionality
Fix database connection
Update user profile page
Add input validation
```

## 5.4 View commit history

```
git log
```

Compact format:

```
git log --oneline
```

View the commit graph:

```
git log --oneline --graph --all
```

**When to use:** Use these commands to inspect previous commits and branch history.

---

# 6. UNDERSTANDING GIT DIFF

`git diff` compares changes.

It does not modify files.

## 6.1 Unstaged changes

```
git diff
```

Compares:

```
HEAD
 |
 v
Working Directory
```

It displays changes that are not staged.

## 6.2 Staged changes

```
git diff --staged
```

Compares:

```
HEAD
 |
 v
Staging Area
```

It displays changes that are ready for the next commit.

`git diff --cached` is an alternative to `git diff --staged`.

## 6.3 Compare two commits

```
git diff HEAD~1 HEAD
```

Compares the previous commit with the current commit.

## 6.4 Compare two branches

```
git diff main..feature-login
```

Displays the file differences between the two branch tips.

## 6.5 Understand diff symbols

Example:

```
 def greet():
-    print("Hello")
+    print("Welcome")
```

Meaning:

- indicates a removed line.
- `+` indicates an added line.
- Unmarked lines provide context.

**When to use:** Use `git diff` before staging, committing or merging changes.

---

# 7. UNDERSTANDING BRANCHES

## 7.1 What is a branch?

A branch is a lightweight pointer to a commit.

It allows developers to work on different features without changing the main development line.

Example:

```
                 feature-login
                       |
                       v
C1 -------- C2 ------- C3
 ^
 |
main
```

The main branch and feature branch can move independently.

**Important:** A branch is not a complete copy of the project. It is a reference to a commit.

## 7.2 Why do we need branches?

Consider a project with these tasks:

- Add login functionality.
- Add payment functionality.
- Add user profile functionality.

Create a separate branch for each task.

```
                  feature-login
                 /
main -----------+------------- feature-payment
                 \
                  feature-profile
```

Developers can work on different features without making incomplete changes to the main branch.

## 7.3 List branches

```
git branch
```

Displays local branches.

```
git branch -r
```

Displays remote-tracking branches.

```
git branch -a
```

Displays local and remote-tracking branches.

The `*` symbol identifies the current branch.

## 7.4 Create a branch

```
git branch feature-login
```

This creates a branch.

It does not switch to the new branch.

## 7.5 Switch branches

```
git switch feature-login
```

This changes the current branch.

Older command:

```
git checkout feature-login
```

## 7.6 Create and switch

```
git switch -c feature-login
```

This creates a new branch and switches to it.

Older equivalent:

```
git checkout -b feature-login
```

## 7.7 Delete a branch

```
git branch -d feature-login
```

Deletes a branch after Git checks that its changes are merged.

Force delete:

```
git branch -D feature-login
```

This can delete an unmerged branch.

**When to use:** Delete a feature branch after you have integrated its work and no longer need it.

---

# 8. UNDERSTANDING HEAD

HEAD is a reference to the current commit.

In normal branch operation, HEAD points to the current branch.

Example:

```
HEAD
 |
 v
main
 |
 v
C3
```

If you switch to another branch:

```
git switch feature-login
```

HEAD now points to `feature-login`.

```
HEAD
 |
 v
feature-login
 |
 v
C4
```

Inspect HEAD:

```
cat .git/HEAD
```

In Windows PowerShell:

```
Get-Content .git/HEAD
```

Example output:

```
ref: refs/heads/feature-login
```

## Detached HEAD

A detached HEAD state occurs when you check out a commit directly instead of a branch.

```
git switch --detach HEAD~1
```

You can inspect the old commit.

However, new commits made in this state are not attached to a normal branch.

Create a branch if you want to keep new work:

```
git switch -c recovery-branch
```

---

# 9. MERGING BRANCHES

## 9.1 What is merging?

Merging integrates changes from one branch into another branch.

Example:

You developed a login feature in `feature-login`.

You now want to add it to `main`.

First, switch to the destination branch:

```
git switch main
```

Then merge:

```
git merge feature-login
```

**What happens?**

Git integrates changes from `feature-login` into `main`.

Important:

- The current branch is the destination.
- The specified branch is the source.
- The source branch is not automatically deleted.

## 9.2 Merge direction

```
Source branch: feature-login
Destination: main

       feature-login
             |
             v
C1 ---------- C2
|
v
main (HEAD)
```

Command:

```
git switch main
git merge feature-login
```

After the merge, the changes from the source branch are integrated into main.

---

# 10. TYPES OF MERGING

## 10.1 Fast-forward merge

A fast-forward merge occurs when the destination branch is an ancestor of the source branch.

Example:

Before merge:

```
C1 -------- C2
 |           |
main       feature
```

Main points to C1.

Feature points to C2.

Main has no new commits.

Command:

```
git switch main
git merge feature
```

After merge:

```
C1 -------- C2
             |
             +---- main
             |
             +---- feature
```

**What happens?**

Git moves the main branch pointer forward to C2.

It does not create a new merge commit.

**When to use:** Use fast-forward when you want a linear history and the destination branch has not moved forward.

## 10.2 Three-way merge

A three-way merge occurs when both branches have new commits.

Example:

Before merge:

```
          C2 (feature)
         /
C1 -----
         \
          C3 (main)
```

Git identifies three commits:

1. C1: Common ancestor.
2. C2: Latest feature commit.
3. C3: Latest main commit.

Git combines the changes.

After merge:

```
          C2 --------
         /            \
C1 -----                M (main)
         \              /
          C3 ----------
```

M is a new merge commit.

A merge commit has two parent commits in this example.

**When to use:** Use a three-way merge when both branches contain independent commits.

## 10.3 Force a merge commit

```
git merge --no-ff feature
```

- `-no-ff` means no fast-forward.

Git creates a merge commit even when fast-forward is possible.

**When to use:** Use this when you want to preserve a separate record of feature integration.

## 10.4 Allow only fast-forward

```
git merge --ff-only feature
```

Git performs the merge only if fast-forward is possible.

If the branches have diverged, Git refuses the merge.

---

# 11. MERGE CONFLICTS

## 11.1 What is a merge conflict?

A merge conflict occurs when Git cannot automatically combine changes.

Example:

Main branch:

```
print("Hello Developer")
```

Feature branch:

```
print("Welcome User")
```

Both branches modify the same line.

Git cannot decide which version is correct.

## 11.2 Conflict markers

Git may show:

```
<<<<<<< HEAD
print("Hello Developer")
=======
print("Welcome User")
>>>>>>> feature-login
```

Meaning:

- `<<<<<<< HEAD`: The current branch version.
- `=======`: Separator.
- `>>>>>>> feature-login`: The incoming branch version.

## 11.3 Resolve a conflict

Step 1: Open the conflicting file.

Step 2: Select or write the correct code.

Step 3: Remove the conflict markers.

Step 4: Stage the resolved file.

```
git add app.py
```

Step 5: Complete the merge.

```
git commit
```

Git creates the merge commit.

## 11.4 Abort a merge

If you want to stop an in-progress merge:

```
git merge --abort
```

Git attempts to restore the state from before the merge.

**When to use:** Use it when you want to cancel a merge that is in progress.

---

# 12. INSPECTING A GIT REPOSITORY

Inspection commands display information. They do not normally change the project.

## 12.1 Repository inspection

| Command | Purpose |
| --- | --- |
| `git status` | View repository state. |
| `git status -sb` | View short status. |
| `git branch` | View local branches. |
| `git branch -r` | View remote-tracking branches. |
| `git branch -a` | View all branches. |
| `git branch -vv` | View upstream information. |
| `git remote -v` | View remote URLs. |

## 12.2 Commit inspection

| Command | Purpose |
| --- | --- |
| `git log` | View complete commit history. |
| `git log --oneline` | View compact history. |
| `git log --graph --oneline --all` | View branch and merge history. |
| `git show HEAD` | View the current commit. |
| `git show HEAD~1` | View the previous commit. |
| `git show <commit-hash>` | View a specific commit. |
| `git show --stat HEAD` | View changed files and statistics. |

## 12.3 Change inspection

| Command | Purpose |
| --- | --- |
| `git diff` | View unstaged changes. |
| `git diff --staged` | View staged changes. |
| `git diff HEAD~1 HEAD` | Compare two commits. |
| `git diff main..feature` | Compare branch tips. |
| `git diff --name-only` | View changed file names. |

## 12.4 Reference inspection

```
git reflog
```

Displays local reference movements.

Example:

```
abc123 HEAD@{0}: merge feature-login
def456 HEAD@{1}: checkout: moving to main
ghi789 HEAD@{2}: commit: Add login
```

**Important difference:**

- `git log` displays commit history.
- `git reflog` displays local movements of HEAD and references.

---

# 13. RESET — SOFT, MIXED AND HARD

## 13.1 What is git reset?

`git reset` moves the current branch reference to another commit.

It can also change the Staging Area and Working Directory.

Consider this history:

```
C1 -------- C2 -------- C3
                         |
                        HEAD
```

You want to move HEAD back to C2.

```
git reset --soft HEAD~1
```

There are three reset modes.

## 13.2 Soft reset

```
git reset --soft HEAD~1
```

What happens?

- HEAD moves to C2.
- The changes from C3 remain staged.
- The Working Directory keeps the changes.

```
HEAD -> C2

Staging Area:
[ C3 changes ]

Working Directory:
[ C3 changes ]
```

**When to use:** Use it when you want to undo a commit but keep its changes staged.

Example:

```
git reset --soft HEAD~1
git commit -m "Correct commit message"
```

## 13.3 Mixed reset

```
git reset --mixed HEAD~1
```

This is the default reset mode.

What happens?

- HEAD moves to C2.
- The Staging Area returns to the state of C2.
- The changes from C3 remain in the Working Directory.
- The changes become unstaged.

```
HEAD -> C2

Staging Area:
[ C2 state ]

Working Directory:
[ C3 changes remain ]
```

**When to use:** Use it when you want to undo a commit and stage the changes again later.

These commands are equivalent:

```
git reset HEAD~1
git reset --mixed HEAD~1
```

## 13.4 Hard reset

```
git reset --hard HEAD~1
```

What happens?

- HEAD moves to C2.
- The Staging Area matches C2.
- The tracked files in the Working Directory match C2.
- Uncommitted changes are discarded.

```
HEAD -> C2

Staging Area:
[ C2 state ]

Working Directory:
[ C2 state ]
```

**When to use:** Use it when you want to discard local changes and return to an earlier commit.

**Warning:** This operation can destroy uncommitted work. Use it with care.

## 13.5 Reset comparison

| Mode | HEAD | Staging Area | Working Directory |
| --- | --- | --- | --- |
| `--soft` | Moves back | Changes remain staged | Changes remain |
| `--mixed` | Moves back | Changes become unstaged | Changes remain |
| `--hard` | Moves back | Matches target commit | Matches target commit |

Memory rule:

- Soft: Keep staged changes.
- Mixed: Keep unstaged changes.
- Hard: Discard local changes.

---

# 14. RESET VS REVERT

These commands have different purposes.

## Reset

```
git reset --hard HEAD~1
```

Moves the branch pointer to an earlier commit.

It changes local history.

## Revert

```
git revert HEAD
```

Creates a new commit that reverses the changes from the selected commit.

Example:

Before revert:

```
C1 ---- C2 ---- C3
```

After revert:

```
C1 ---- C2 ---- C3 ---- C4
                         |
                    Revert C3
```

C4 reverses the changes introduced by C3.

**When to use:**

- Use reset for local history correction.
- Use revert to undo changes in shared history.

## Revert a merge commit

```
git revert -m 1 <merge-commit-hash>
```

- `m 1` selects the first parent as the mainline.

Git creates a new commit that reverses the changes introduced by the merge relative to that parent.

---

# 15. REMOTE REPOSITORIES

## 15.1 What is a remote repository?

A remote repository is a repository stored on another computer or server.

GitHub is a common example.

```
LOCAL COMPUTER                 GITHUB
+----------------+             +----------------+
|                |             |                |
| Local Repo     |  <------->  | Remote Repo    |
|                |             |                |
| main           |             | main           |
| feature-login  |             | feature-login  |
|                |             |                |
+----------------+             +----------------+
```

A remote connection normally refers to the repository, not just one branch.

## 15.2 View remote connections

```
git remote -v
```

Example:

```
origin  https://github.com/user/project.git (fetch)
origin  https://github.com/user/project.git (push)
```

## 15.3 Add a remote

```
git remote add origin https://github.com/user/project.git
```

This adds a remote connection.

`origin` is a nickname for the remote repository.

It is a common default name. It is not a special Git command.

## 15.4 Remove a remote

```
git remote remove origin
```

This removes the remote connection from the local repository.

It does not delete the repository on GitHub.

## 15.5 Clone a repository

```
git clone https://github.com/user/project.git
```

What happens?

- Git creates a local repository.
- Git downloads repository history and data.
- Git configures the remote under the name `origin`.
- Git normally checks out the remote's default branch.

**Important:** A clone normally creates local tracking references for the remote branches. It does not create local working branches for every remote branch.

## 15.6 Connect an existing local repository

First, create an empty repository on GitHub.

Then:

```
git remote add origin https://github.com/user/project.git
```

Check the current branch:

```
git branch
```

Push it:

```
git push -u origin main
```

---

# 16. UNDERSTANDING -U AND UPSTREAM TRACKING

This is an important detail in remote Git operations.

## 16.1 What is -u?

- `u` is short for:

```
--set-upstream
```

Example:

```
git push -u origin feature-login
```

This command performs two operations:

1. Pushes `feature-login` to `origin`.
2. Sets `origin/feature-login` as the upstream branch for the local branch.

Diagram:

```
LOCAL                         REMOTE

feature-login  ------------>  origin/feature-login
       |                              |
       +------- TRACKING -------------+
```

The local branch now tracks the remote branch.

## 16.2 Why do we need upstream tracking?

Without upstream tracking, you may need to specify the remote and branch:

```
git push origin feature-login
git pull origin feature-login
```

After setting upstream, you can normally use:

```
git push
git pull
```

Git knows the default remote branch for the current local branch.

## 16.3 Check upstream information

```
git branch -vv
```

Example:

```
* main           abc123 [origin/main] Initial commit
  feature-login  def456 [origin/feature-login] Add login
```

## 16.4 Other important uses of `u`

The meaning of an option depends on the command.

Examples:

```
git push -u origin main
```

Here, `-u` means `--set-upstream`.

```
git branch -u origin/main
```

This sets the upstream branch for the current local branch.

Do not assume that `-u` has the same meaning in every Git command.

---

# 17. FETCH VS PULL

These commands retrieve updates from a remote repository.

## 17.1 Git fetch

```
git fetch origin
```

What happens?

- Git downloads new remote objects and commits.
- Git updates remote-tracking references.
- Git does not automatically merge the changes into the current local branch.
- Your current working files normally remain unchanged.

Diagram:

```
GITHUB                         LOCAL

origin/main  --------FETCH----> origin/main
                                    |
                                    v
                              Updated reference

                              Local main
                              Not merged yet
```

**When to use:** Use fetch when you want to inspect remote changes before integrating them.

## 17.2 Git pull

```
git pull
```

What happens?

Git performs two main operations:

```
git pull
    |
    v
git fetch
    |
    v
Integrate remote changes
    |
    v
Merge or rebase
```

The integration method depends on your configuration and command options.

**When to use:** Use pull when you want to update your current local branch with remote changes.

## 17.3 Fetch vs Pull

| Fetch | Pull |
| --- | --- |
| Downloads remote updates. | Downloads and integrates updates. |
| Does not automatically merge into the current branch. | Normally integrates into the current branch. |
| Allows inspection before integration. | Updates the current branch. |

## 17.4 Inspect remote changes after fetch

```
git fetch origin
git log main..origin/main --oneline
```

This shows commits that are in `origin/main` but not in local `main`.

Compare the file changes:

```
git diff main..origin/main
```

---

# 18. PUSH

## 18.1 What is git push?

```
git push origin main
```

Git sends local commits to the remote repository.

```
LOCAL                         GITHUB

C1 ---- C2 ---- C3  --------> C1 ---- C2 ---- C3
```

**When to use:** Use push when you want to publish local commits.

Important:

- `git commit` saves changes locally.
- `git push` sends commits to the remote.
- A successful commit does not mean that GitHub has been updated.

---

# 19. IMPORTANT REMOTE BRANCH CONCEPTS

## 19.1 Local branch

A local branch is a branch that you can check out and work on.

Example:

```
git switch main
```

## 19.2 Remote-tracking branch

A remote-tracking branch is a local reference to the last known state of a remote branch.

Example:

```
origin/main
origin/feature-login
```

These references are updated by operations such as fetch and pull.

They are not the remote branches themselves.

## 19.3 Create a local branch from a remote branch

```
git switch --track origin/feature-login
```

This creates a local branch and sets its upstream.

## 19.4 Origin vs Upstream

These terms are related but different.

**Origin:**

A common name for the remote repository that you cloned or added.

**Upstream:**

A remote branch that a local branch tracks.

Example:

```
Remote repository: origin

Local branch: main
Upstream: origin/main
```

In fork-based development, developers often use:

```
origin   -> Their GitHub fork
upstream -> The original project repository
```

---

# 20. GIT STASH

## 20.1 What is stash?

Stash temporarily saves uncommitted changes.

Example:

You are working on a feature. You must switch to another branch. Your current changes are not ready for a commit.

You can use:

```
git stash
```

Git saves the changes and restores a clean working state.

## 20.2 Useful stash commands

```
git stash
```

Save changes.

```
git stash list
```

View saved stashes.

```
git stash pop
```

Apply the latest stash and remove it from the stash list if successful.

```
git stash apply
```

Apply the latest stash but keep it in the stash list.

```
git stash drop
```

Delete the latest stash entry.

```
git stash -u
```

Include untracked files in the stash.

**When to use:** Use stash when you need to temporarily save unfinished work without creating a commit.

---

# 21. OTHER IMPORTANT FILE COMMANDS

## 21.1 Restore a file

Discard unstaged changes in a file:

```
git restore app.py
```

Restore a file from the staging area:

```
git restore --staged app.py
```

This unstages the file. It does not discard its working-directory changes.

## 21.2 Remove a tracked file

```
git rm app.py
```

This removes the file and stages the deletion.

## 21.3 Rename a file

```
git mv old.py new.py
```

This renames a file and stages the change.

## 21.4 Ignore files

Create a `.gitignore` file.

Example:

```
__pycache__/
.env
venv/
*.log
```

Git ignores matching untracked files.

**Important:** `.gitignore` does not automatically stop Git from tracking files that are already tracked.

---

# 22. PULL REQUESTS (PR)

## 22.1 What is a Pull Request?

A Pull Request is a request to integrate changes from one branch into another branch.

It is a GitHub collaboration feature.

Example:

```
LOCAL DEVELOPMENT

main
 |
 C1
  \
   C2 ---- C3
          |
    feature-login
```

Push the feature branch:

```
git push -u origin feature-login
```

Then create a Pull Request on GitHub:

```
SOURCE BRANCH          TARGET BRANCH

feature-login  ------>  main
```

The team can now review the changes.

## 22.2 Pull Request workflow

```
1. Clone repository
        |
        v
2. Create feature branch
        |
        v
3. Modify files
        |
        v
4. Stage and commit
        |
        v
5. Push feature branch
        |
        v
6. Create Pull Request
        |
        v
7. Code review
        |
        v
8. Approval
        |
        v
9. Merge Pull Request
        |
        v
10. Update local main
```

## 22.3 What happens during code review?

Other developers inspect the proposed changes.

They can:

- Approve the changes.
- Request changes.
- Add comments.
- Discuss the implementation.

After the required checks and approvals, the PR can be merged.

## 22.4 PR merge options

GitHub commonly provides three merge options.

**Merge commit**

Creates a merge commit and preserves the branch history.

**Squash and merge**

Combines the feature branch commits into one commit on the target branch.

**Rebase and merge**

Replays the feature commits on top of the target branch and integrates them without a merge commit.

These options change the resulting commit history.

---

# 23. COMPLETE GIT WORKFLOW — COMMAND REFERENCE

## Starting a new project

```
mkdir project
cd project
git init
git add .
git commit -m "Initial commit"
```

## Connect to GitHub

```
git remote add origin <repository-url>
git push -u origin main
```

## Clone an existing project

```
git clone <repository-url>
cd project
```

## Create a feature branch

```
git switch -c feature-login
```

## Save changes

```
git status
git add .
git diff --staged
git commit -m "Add login functionality"
```

## Push the feature branch

```
git push -u origin feature-login
```

## Create a Pull Request

Open GitHub.

Select the source branch `feature-login`.

Select the target branch `main`.

Create the Pull Request.

## Update local main after merge

```
git switch main
git pull origin main
```

## Delete local feature branch

```
git branch -d feature-login
```

## Delete remote feature branch

```
git push origin --delete feature-login
```

---

# 24. QUICK COMMAND REFERENCE

| Command | Purpose |
| --- | --- |
| `git init` | Initialise a repository. |
| `git clone URL` | Clone a repository. |
| `git status` | Check repository status. |
| `git add FILE` | Stage changes. |
| `git add .` | Stage changes in the current directory. |
| `git commit -m "MSG"` | Create a commit. |
| `git log --oneline` | View commit history. |
| `git diff` | Inspect unstaged changes. |
| `git diff --staged` | Inspect staged changes. |
| `git branch` | List local branches. |
| `git switch BRANCH` | Switch branches. |
| `git switch -c BRANCH` | Create and switch branches. |
| `git merge BRANCH` | Merge a branch into the current branch. |
| `git merge --abort` | Abort an in-progress merge. |
| `git branch -d BRANCH` | Delete a merged branch. |
| `git reset --soft HEAD~1` | Undo the last commit and keep changes staged. |
| `git reset --mixed HEAD~1` | Undo the last commit and keep changes unstaged. |
| `git reset --hard HEAD~1` | Undo the last commit and discard local changes. |
| `git revert HEAD` | Create a commit that reverses the last commit. |
| `git reflog` | Inspect local reference movements. |
| `git remote -v` | View remote URLs. |
| `git remote add` | Add a remote. |
| `git fetch` | Download remote updates. |
| `git pull` | Fetch and integrate remote updates. |
| `git push` | Upload local commits. |
| `git push -u origin BRANCH` | Push and set upstream tracking. |
| `git stash` | Temporarily save changes. |
| `git restore FILE` | Discard unstaged changes in a file. |
| `git restore --staged FILE` | Unstage a file. |

---

# 25. IMPORTANT CONCEPTS TO REMEMBER

1. `git add` stages changes. It does not create a commit.
2. `git commit` saves changes in the local repository.
3. `git push` sends local commits to the remote repository.
4. `git fetch` downloads remote updates. It does not automatically merge them.
5. `git pull` fetches and integrates remote changes.
6. A branch is a pointer to a commit.
7. HEAD normally points to the current branch.
8. A merge does not automatically delete the source branch.
9. A fast-forward merge does not create a merge commit.
10. A three-way merge normally creates a merge commit.
11. A merge commit has two parents in a normal two-branch merge.
12. `git diff` inspects changes. It does not modify them.
13. `git reflog` helps you inspect previous local reference movements.
14. `git reset --soft` keeps changes staged.
15. `git reset --mixed` keeps changes unstaged.
16. `git reset --hard` discards local changes.
17. `git revert` creates a new commit to reverse changes.
18. `u` sets upstream tracking during a push.
19. `origin` is a remote name, not a special repository type.
20. A Pull Request is a collaboration feature on platforms such as GitHub. It is not a basic Git command.

---