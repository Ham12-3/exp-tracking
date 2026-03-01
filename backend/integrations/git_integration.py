"""Git integration for experiment tracking."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class RepoInfo:
    branch: str
    commit_hash: str
    commit_short: str
    commit_message: str
    is_dirty: bool
    remote_url: str


class GitIntegration:
    """Tracks git state for experiment reproducibility."""

    def __init__(self, repo_path: str = ".") -> None:
        self.repo_path = Path(repo_path).resolve()

    def _run(self, *args: str) -> str:
        result = subprocess.run(
            ["git", *args],
            cwd=self.repo_path,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()

    def get_current_commit(self) -> str:
        """Get the current commit hash."""
        return self._run("rev-parse", "HEAD")

    def get_branch(self) -> str:
        """Get the current branch name."""
        return self._run("rev-parse", "--abbrev-ref", "HEAD")

    def get_repo_info(self) -> RepoInfo:
        """Get comprehensive repo info."""
        commit = self.get_current_commit()
        return RepoInfo(
            branch=self.get_branch(),
            commit_hash=commit,
            commit_short=commit[:7] if commit else "",
            commit_message=self._run("log", "-1", "--pretty=%s"),
            is_dirty=bool(self._run("status", "--porcelain")),
            remote_url=self._run("remote", "get-url", "origin"),
        )

    def get_diff_summary(self, from_commit: str, to_commit: str = "HEAD") -> dict[str, Any]:
        """Get a summary of changes between two commits."""
        stat = self._run("diff", "--stat", from_commit, to_commit)
        files = self._run("diff", "--name-only", from_commit, to_commit)
        return {
            "from_commit": from_commit,
            "to_commit": to_commit,
            "files_changed": files.split("\n") if files else [],
            "stat": stat,
        }

    def get_experiment_tags(self) -> dict[str, str]:
        """Generate tags for an experiment from the current git state."""
        try:
            info = self.get_repo_info()
            return {
                "git.branch": info.branch,
                "git.commit": info.commit_hash,
                "git.commit_short": info.commit_short,
                "git.message": info.commit_message,
                "git.dirty": str(info.is_dirty),
            }
        except Exception:
            return {}
