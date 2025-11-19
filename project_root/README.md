# Binance Futures Order Bot (skeleton)

This repository contains a CLI-based skeleton for the Binance Futures Order Bot assignment. It includes:

- `src/market_orders.py`: CLI for simulated market orders (validation + logging)
- `src/limit_orders.py`: CLI for simulated limit orders (validation + logging)
- `src/advanced/oco.py`: Simulated OCO order example
- `src/advanced/twap.py`: Simulated TWAP strategy example
- `src/logger_setup.py`: Centralized logger that writes `bot.log` with rotation
- `bot.log`: runtime log file (generated)
- `report.md`: placeholder for report content


Quick start

Notes: this project uses a `project_root/` folder that contains the `src/` directory and `requirements.txt`.
Make sure your current working directory is the `project_root` folder before running the `pip install -r requirements.txt` command.

1. Create a virtual environment (recommended):

```bash
# change to the project folder that contains `requirements.txt` and `src/`
cd '/Users/v.saikiranreddy/Desktop/Python 123/project_root'

python3 -m venv .venv
source .venv/bin/activate
# now install dependencies from the file in the current folder
pip install -r requirements.txt
```

Alternative: if you prefer to run `pip install` from a different directory, point to the requirements file explicitly:

```bash
pip install -r '/Users/v.saikiranreddy/Desktop/Python 123/project_root/requirements.txt'
```

Copy/paste caution

- When copying command blocks into your terminal, paste the entire block (including newlines) or paste one command at a time. Avoid pasting a comment and a command on the same physical line — e.g. do not paste `# comment` and the following command on the same line — that can cause `zsh: command not found: #` errors in some terminals.

2. Run a simulated market order (dry-run):

You can run the scripts either from the `project_root` directory (where the real scripts live under `src/`), or from the workspace root using the convenience wrapper scripts provided at the repository root. Running from the wrapper scripts is convenient when you prefer not to `cd` into `project_root`.

From `project_root`:

```bash
# when your current folder is project_root
python src/market_orders.py BTCUSDT BUY 0.001 --dry-run
```

From workspace root (convenience wrapper):

```bash
# when your current folder is the workspace root (contains project_root/)
python market_orders.py BTCUSDT BUY 0.001 --dry-run
```

Commands summary (copy-paste)

```bash
# Run from workspace root using wrappers
python market_orders.py BTCUSDT BUY 0.001 --dry-run
python limit_orders.py BTCUSDT SELL 0.002 56000 --dry-run
python oco.py BTCUSDT SELL 0.001 54000 60000 --dry-run
python twap.py BTCUSDT BUY 0.01 --slices 4 --dry-run

# Run from project_root (alternate)
cd '/Users/v.saikiranreddy/Desktop/Python 123/project_root'
python src/market_orders.py BTCUSDT BUY 0.001 --dry-run
python src/limit_orders.py BTCUSDT SELL 0.002 56000 --dry-run
python src/advanced/oco.py BTCUSDT SELL 0.001 54000 60000 --dry-run
python src/advanced/twap.py BTCUSDT BUY 0.01 --slices 4 --dry-run
```

3. Run a simulated limit order (dry-run):

From `project_root`:

```bash
python src/limit_orders.py BTCUSDT SELL 0.002 56000 --dry-run
```

From workspace root (wrapper):

```bash
python limit_orders.py BTCUSDT SELL 0.002 56000 --dry-run
```

4. Run OCO example (dry-run):

From `project_root`:

```bash
python src/advanced/oco.py BTCUSDT SELL 0.001 54000 60000 --dry-run
```

From workspace root (wrapper):

```bash
python oco.py BTCUSDT SELL 0.001 54000 60000 --dry-run
```

5. Run TWAP example (dry-run):

From `project_root`:

```bash
python src/advanced/twap.py BTCUSDT BUY 0.01 --slices 4 --dry-run
```

From workspace root (wrapper):

```bash
python twap.py BTCUSDT BUY 0.01 --slices 4 --dry-run
```

Logging

- All actions and errors are logged to `bot.log` (project root) and to stdout.

Troubleshooting

- If you see an error like "Could not open requirements file: No such file or directory: 'requirements.txt'", you are likely running the `pip install -r requirements.txt` command from the parent folder. `requirements.txt` lives in `project_root/`. Fix this by `cd`-ing into the `project_root` folder (see step 1) or by using the explicit path to the file.
- Verify you are using the virtual environment's `python` and `pip` via `which python` and `which pip`.

Git & secrets

- Before committing, add `.env` and your virtual environment to `.gitignore`:

```text
.venv/
.env
bot.log
```

- Use `.env.example` as a template for required environment variables and never commit real API keys.

Notes for submission

- Replace the simulated exchange logic with real Binance Futures API code only after adding API keys and handling rate limits.
- Add `report.md` content and convert to `report.pdf` for final submission.
