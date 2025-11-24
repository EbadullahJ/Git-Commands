import os

"""This is a simple script to initialize a git repository,
  add all files to staging, commit changes, and push to remote repository."""
  #A dummy pracitse just to get the hang of git commands
def git_init():
    """Initialize a git repository."""
    os.system("git init")

def git_add_all():
    """Add all files to staging."""
    os.system("git add .")

def git_commit(message):
    """Commit changes with a message."""
    os.system(f'git commit -m "{message}"')

def git_push(branch="master"):
    """Push commits to remote repository."""
    os.system(f"git push origin {branch}")

if __name__ == "__main__":
    # Example usage
    git_init()
    git_add_all()
    git_commit("Initial commit")
    git_push()
