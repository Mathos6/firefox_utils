# closetab

A small script to close Firefox tabs matching a given domain, using Marionette.

## Requirements

- Firefox
- Python 3
- `marionette_driver`

## Setup

### 1. Launch Firefox with Marionette enabled

```bash
firefox --marionette --remote-allow-system-access
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install `marionette_driver`

```bash
pip install marionette_driver
```

## Usage

Run the script with a domain to match (not the full URL):

```bash
python3 closetab.py claude.ai
```

This will close every tab, in every window, whose URL contains `claude.ai`.

### Example

```bash
python3 closetab.py github.com
```

This closes all open tabs on `github.com`, across all Firefox windows.
