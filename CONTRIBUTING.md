# Contributing

## From question to fix

1. Someone asks about an error in **Discussions → Q&A**.
2. Anyone answers. The person who asked marks the reply that worked.
3. The answer becomes one file in `fixes/`, in its own pull request.
4. If the person who asked helped write or test the fix, credit them as co-author.

## Add a fix

Create a file in `fixes/`, such as `git-not-a-repo.json`:

```json
{
  "title": "This folder isn't a Git repository",
  "match": "fatal: not a git repository",
  "example": "fatal: not a git repository (or any of the parent directories): .git",
  "why": "Git looks for a hidden .git folder here and in the folders above, and found none.",
  "fix": [
    "Start a repository in your project folder:",
    "$ git init"
  ],
  "credits": ["your-github-username"]
}
```

- `match` is a Python regular expression. In JSON, write each backslash twice.
- Use `{1}` to reuse a part captured by `match`. Capture only safe characters, such as `([\\w.-]+)`, because the text can end up in a command.
- Start commands with `$ `. Other lines are shown as plain text.
- Try the fix on a real machine first. Don't suggest commands that delete files or force-push.

Then check it:

```bash
python3 whybroke --check
python3 -m unittest discover tests
```

## Credit a co-author

End the commit message with a blank line and then:

```
Co-authored-by: Their Name <email-on-their-github-account>
```
