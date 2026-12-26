
# Save Downloaded Notes Safely

## Project Description
This project safely saves downloaded notes into a folder. It cleans filenames, handles duplicate files, avoids overwriting different content, and uses temporary files for safe writing.

## Requirements
- Python 3
- pytest for running tests
- Git Bash for running the Bash script on Windows

## How to Run

Run the Python program:

```bash
python place_notes.py downloads.json test_output
```

Run the tests:

```bash
python -m pytest -v
```

Run the Bash check script:

```bash
bash notes_check.sh test_output
```

## Test Results
All 11 automated tests passed using pytest.

## Design Choices
- Used Python standard libraries.
- Used case-insensitive filename comparisons.
- Used SHA-free byte comparison to identify identical files.
- Used temporary files and os.replace for safe writing.
- Used numbered suffixes to avoid overwriting different content.

## Known Limitations
- The Bash script requires a Bash environment.
- The program expects the input JSON to follow the provided structure.

## Unfinished Items
- None currently.

## AI and External Help
ChatGPT assisted with code drafting and debugging. I ran the Python program and verified that all 11 tests passed.
