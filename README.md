# Git Commands Cheat Sheet

A quick reference guide for common Git commands, suitable for beginners and intermediate users.

---

## Table of Contents

* [Basic Git Commands](#basic-git-commands)
* [Additional Git Commands](#additional-git-commands)
* [Git Configuration](#git-configuration)
* [Resources](#resources)

---

## Basic Git Commands

| Command                            | Description                                                                        |
| ---------------------------------- | ---------------------------------------------------------------------------------- |
| `git init`                         | Initialize a new Git repository (one-time command per project).                    |
| `git add .`                        | Add all files in the current directory to the staging area.                        |
| `git commit -m "message"`          | Commit staged changes to the local repository with a message.                      |
| `git remote add origin <repo-url>` | Link a local repository to a remote GitHub repository (one-time command per repo). |
| `git remote -v`                    | View the linked remote repositories.                                               |
| `git push origin master`           | Push your local commits to the remote repository.                                  |

---

## Additional Git Commands

| Command                | Description                                         |
| ---------------------- | --------------------------------------------------- |
| `git clone <repo-url>` | Clone a remote repository to your local machine.    |
| `git status`           | Show the current status of files in the repository. |
| `git log`              | View a list of previous commits along with details. |

---

## Git Configuration

Before using Git for the first time, configure your user details:

```bash
git config --global user.name "Ebadullah Jamal"
git config --global user.email "ebadullahjamal394@gmail.com"
```

---

## Resources

* [Git Cheat Sheet (GitHub Education)](https://education.github.com/git-cheat-sheet-education.pdf)
* [Official Git Documentation](https://git-scm.com/doc)

---

✅ **Tips**:

* Always commit frequently with meaningful messages.
* Check `git status` before adding or committing changes.
* Use `git log` to track your project history.
