# Auto Android – Sample Automation Layout

This repository demonstrates a lightweight project structure for Android automation built around `uiautomator2`. Everything under `src/` is organized by responsibility so you can quickly plug in your own automation flows.

## Project Structure

```
├── config/          # YAML configuration for devices and apps
├── src/
│   ├── core/        # Base automation classes and device helpers
│   ├── automations/ # Individual automation implementations
│   ├── utils/       # Logging + helper utilities
│   └── database/    # Simple SQLite run history
├── downloads/       # Generated screenshots/downloads
├── logs/            # Log files & SQLite DB
├── tests/           # Lightweight regression tests
└── main.py          # Entry-point that wires everything together
```

## Quickstart

1. **Install dependencies**

   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

2. **Run the demo automation**

   ```bash
   python main.py --automation anime
   ```

   The script:

   - Loads configuration from `config/settings.yaml` and `config/apps.yaml`
   - Connects to a real device via `uiautomator2` (falls back to a dummy device)
   - Executes `AnimeDownloaderAutomation`, saving a screenshot to `downloads/`
   - Logs the result to `logs/automation.log` and stores metadata in `logs/runs.db`

3. **Try your own automation**

   - Duplicate `src/automations/custom_automation.py`
   - Point `name` to a key inside `config/apps.yaml`
   - Implement the `run()` method and return a `RunResult`
   - Register the automation in `main.py`

## Tests

Run the included smoke test (uses the dummy device, so no hardware required):

```bash
python -m pytest tests
```

## Extending

- Put reusable device logic under `src/core`
- Keep configuration in YAML so automations stay declarative
- Use the `DBManager` to track run history or expose results via an API later on

This setup is intentionally minimal but production ready: add scheduling, richer database models, or cloud storage as needed.
