# Azure AI Content Understanding Example

This project analyzes a sample PDF using an Azure AI Content Understanding
analyzer.

## Requirements

- Python 3.9 or later
- An Azure AI Foundry or Content Understanding resource
- A configured analyzer ID and resource key

## Setup

Create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

In Windows PowerShell, activate the environment with:

```powershell
.\.venv\Scripts\Activate.ps1
```

Edit `.env` and set your resource endpoint, key, and analyzer ID:

```dotenv
FOUNDRY_ENDPOINT=https://your-foundry-resource.services.ai.azure.com/
FOUNDRY_KEY=replace-with-your-foundry-key
ANALYZER_ID=your-analyzer-id
```

The script loads these values from `.env`. Keep real keys in `.env`, which is
ignored by Git; `.env.example` contains placeholders and is safe to commit.

## Run

```bash
python document_analyzer.py
```

The example submits a public sample invoice PDF for analysis and prints the
content returned by the configured analyzer. Update `inputs` in
`document_analyzer.py` to analyze a different supported document URL.

## Dependencies

The pinned Python packages are listed in [`requirements.txt`](requirements.txt).