# aiOla Technical Support Assignment

## API Key  
Generated under project name `aiOlaAssignment`:
```
ak_2a497bebf59b9828a39fdeff8211b188086be1d89cc0774f38610f355d9ad1c3
```

## Environment Setup

- IDE: PyCharm
- Interpreter: Python 3.8 (initially), later updated to Python 3.10+
- Virtual environment recommended

## Installation

As per documentation:
```
pip install 'aiola[mic]'
```

## Error Reproduction

Ran the Quickstart Python code provided in aiOla's documentation.  
Received the following error:
```
Traceback (most recent call last):
  File ".../iOlaTask/iolaTechnicalSupport.py", line 3, in <module>
    from aiola import AiolaClient, MicrophoneStream 
ModuleNotFoundError: No module named 'aiola'
```

## Diagnosis Steps

- Confirmed `aiola` is listed under `pip list`
- Visited PyPI to verify package name and structure: https://pypi.org/project/aiola/
- Attempted `pip install aiola` without `[mic]` – issue persisted
- Noticed documentation states Python 3.10+ is required
- Upgraded pip:
```
python.exe -m pip install --upgrade pip
```

## Solution

Steps to resolve the issue:

1. Switched interpreter to Python 3.10+
2. Reinstalled the SDK manually using PyCharm:
   - Hover over `aiola` in code and select "Install Package"
   - Alternatively:
     - Go to `File > Settings (or Preferences on macOS) > Project: [aiOlaTask] > Python Interpreter`
     - Click the `+` icon, search for `aiola`, and install

After these steps, the import issue was resolved.

## Final Outcome

The aiOla SDK successfully installed and ran using:
- Python 3.10+
- Updated pip version
- Manual installation via IDE if CLI installation fails

