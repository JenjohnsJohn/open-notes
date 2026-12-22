# open-notes

**Developer preview · MIT**

## Purpose

Keep a version history of local notes.

## Run

Requires Python 3.12 or later. Run `python app.py` from a fresh working directory, enter one command per line, and type `quit` when finished.

```text\nwrite list "red"\nwrite list "blue"\nprevious list\nread list\nshow\nbackup\nquit\n```

The application saves state atomically in `open-notes.json`. `backup` replaces the previous snapshot, and `restore` replaces the current state from that trusted local snapshot.

## Commands

`write TITLE "text"`, `previous TITLE`, and `read TITLE`.

## Test

Run `python -m unittest -v`. The test completes a user journey, reopens saved state, damages a temporary state file, restores its backup, and verifies that a rejected command does not change recovered data.

## Limitations

Plain text only. Returning to the previous version appends a copy to history. This preview supports one local writer. State and backup files are plaintext. Keep personal data and credentials out of both files.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

