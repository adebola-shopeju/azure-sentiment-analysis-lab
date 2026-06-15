# Azure Sentiment Analysis Lab

## Overview
This project uses Azure AI Language Service to perform sentiment analysis on customer reviews using Python.

## Azure Resources Used
- **Service:** Azure AI Language Service
- **Resource Name:** sentiment-analysis-lab-shopeju
- **Region:** East US
- **Pricing Tier:** Free F0

## Environment Setup

### Requirements
- Python 3.x
- Azure AI Text Analytics SDK

### Installation
```bash
python3 -m venv venv
source venv/bin/activate
pip install azure-ai-textanalytics
```

### Configuration
Set your Azure API key as an environment variable:
```bash
export AZURE_KEY="your_azure_key_here"
```

## How To Run
```bash
python3 sentiment_analysis.py
```

## Sample Results
| Review | Sentiment | Positive | Negative | Neutral |
|--------|-----------|----------|----------|---------|
| I absolutely love this product! | POSITIVE | 100% | 0% | 0% |
| This is the worst experience ever | NEGATIVE | 0% | 100% | 0% |
| It was okay, nothing special | NEUTRAL | 1% | 1% | 98% |
| Amazing quality and fast delivery! | POSITIVE | 100% | 0% | 0% |
| Battery terrible but screen beautiful | POSITIVE | 95% | 4% | 0% |

## Security
- API keys are never hardcoded in the source code
- Keys are stored as environment variables using `os.environ.get()`
- `.env` files are excluded from version control
