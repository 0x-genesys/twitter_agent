# Tools Directory

This directory contains Python scripts for deterministic execution.

## Structure
- Each tool should be a self-contained Python script
- Tools should handle API calls, data transformations, file operations, database queries
- Use `.env` for credentials and API keys

## Template
```python
import os
import requests

def main():
    # Load credentials from .env
    api_key = os.getenv("API_KEY")
    
    # Tool logic here
    pass

if __name__ == "__main__":
    main()
```
