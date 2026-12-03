# Azure AI Content Understanding Example

This project uses the Azure AI Content Understanding SDK to submit a public
sample invoice PDF to a configured document analyzer and print the analysis
result.

## Requirements

- Python 3.9 or later
- An Azure AI Foundry or Content Understanding resource with a deployed
  document analyzer
- The resource endpoint and key, plus the analyzer ID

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
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set the endpoint and key for the same resource as your
document analyzer:

```dotenv
FOUNDRY_ENDPOINT=https://your-foundry-resource.services.ai.azure.com/
FOUNDRY_KEY=your-foundry-key
DOCUMENT_ANALYZER_ID=your-deployed-document-analyzer-id
```

The script loads these values from `.env`. Keep real keys in `.env`, which is
ignored by Git; `.env.example` contains placeholders and is safe to commit.
`AUDIO_ANALYZER_ID` is also present in the example template for future use, but
the current script does not read it.

## Run

```bash
python document_analyzer.py
```

`document_analyzer.py` creates a `ContentUnderstandingClient`, starts an
analysis with `begin_analyze`, waits for the operation to finish, and prints
each returned content item's type, ID, text, and metadata. The current input is
a public sample invoice PDF URL. To analyze another document, update the URL
in the `inputs` list to a URL the service can access and that uses a supported
file format.

## Troubleshooting

- **Missing endpoint, key, or analyzer ID:** check the names in `.env`; the
  analyzer ID variable is `DOCUMENT_ANALYZER_ID`.
- **Authentication or analyzer errors:** verify that the key and deployed
  analyzer belong to the resource specified by `FOUNDRY_ENDPOINT`.
- **Analysis cannot access the input:** confirm the document URL is reachable
  by the service and points to a supported file.

## Dependencies

The pinned Python packages are listed in [`requirements.txt`](requirements.txt).