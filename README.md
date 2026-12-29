# whybroke

Explains terminal errors in plain words and shows how to fix them. Made for students using Ubuntu, Git and Python. Works offline.

```
$ whybroke python3 app.py
ModuleNotFoundError: No module named 'requests'

Python can't find 'requests'
The package isn't installed for the Python you are running, or your virtual environment isn't active.

  Create and activate a virtual environment, then install it:
    python3 -m venv .venv
    source .venv/bin/activate
    pip install requests
```

It only prints suggestions. It never runs a fix for you.

## Install

You need Python 3. There is nothing else to install.

```bash
git clone https://github.com/JissxAbrahm/whybroke.git ~/.whybroke
mkdir -p ~/.local/bin
ln -s ~/.whybroke/whybroke ~/.local/bin/whybroke
```

If the command isn't found, log out and back in. To update, run `git -C ~/.whybroke pull`.

## Use

```bash
whybroke git push               # run a command and explain its error
python3 app.py 2>&1 | whybroke  # explain output from a pipe
whybroke --list                 # show every error it knows
```

## It doesn't know my error

[Ask in Discussions](https://github.com/JissxAbrahm/whybroke/discussions/new?category=q-a). Once your question is solved, the answer can become a new fix, with you as co-author if you help write it. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
