# LLM-Based Input Validator

An LLM-powered validation script that validates user profile data using Mistral AI. The LLM is the sole validator — no external validation libraries are used.

## 📊 Eval Results

**All 11/11 tests passed!**

![Promptfoo Results](docs/promptfoo-results.png)

See detailed eval output: [eval-2026-01-20T05_52_33-table.json](eval-2026-01-20T05_52_33-table.json)

| Test | Description | Result |
|------|-------------|--------|
| 1 | Valid user profile - all fields correct | ✅ PASS |
| 2 | Invalid - empty name, bad email, invalid country | ✅ PASS |
| 3 | Partial input - missing fields OK | ✅ PASS |
| 4 | Null values - not errors | ✅ PASS |
| 5 | Age below 18 - warning not error | ✅ PASS |
| 6 | Short name - warning | ✅ PASS |
| 7 | Negative age - error | ✅ PASS |
| 8 | Disposable email - warning | ✅ PASS |
| 9 | Phone/country mismatch - warning | ✅ PASS |
| 10 | Invalid E.164 phone - error | ✅ PASS |
| 11 | Empty object - no hallucinated errors | ✅ PASS |

## 🏗️ Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Input JSON     │────▶│  validate_user.py│────▶│  validator.py   │
│  (user.json)    │     │  (CLI Entry)     │     │  (Core Logic)   │
└─────────────────┘     └──────────────────┘     └────────┬────────┘
                                                          │
                                                          ▼
                        ┌──────────────────┐     ┌─────────────────┐
                        │  Output JSON     │◀────│  llm_client.py  │
                        │  (stdout)        │     │  (Mistral API)  │
                        └──────────────────┘     └────────┬────────┘
                                                          │
                                                          ▼
                                                 ┌─────────────────┐
                                                 │   Mistral AI    │
                                                 │   (LLM Engine)  │
                                                 └─────────────────┘
```

## 📁 Project Structure

```
llm-input-validator/
├── src/
│   ├── validate_user.py    # CLI entry point
│   ├── validator.py        # Core validation logic with retry
│   └── llm_client.py       # Mistral AI client wrapper
├── prompts/
│   └── user_validator.txt  # LLM prompt template
├── evals/
│   ├── valid.json          # Valid test input
│   ├── invalid.json        # Invalid test input
│   └── invalid2.json       # Additional test case
├── docs/
│   └── promptfoo-results.png
├── promptfooconfig.yaml    # Promptfoo eval configuration
├── eval-*.json             # Eval results (detailed output)
├── requirements.txt
├── .env.example
└── README.md
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.10+
- Node.js (for Promptfoo)
- Mistral AI API key

### Step 1: Clone and Install Dependencies

```bash
git clone <repository-url>
cd llm-input-validator

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install Python dependencies
pip install -r requirements.txt
```

### Step 2: Get Mistral AI API Key

1. Go to [Mistral AI Console](https://console.mistral.ai/)
2. Sign up or log in
3. Navigate to **API Keys** section
4. Click **Create new key**
5. Copy the generated API key

### Step 3: Create .env File

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Mistral API key
```

Your `.env` file should look like:
```env
MISTRAL_API_KEY=your_actual_api_key_here
MISTRAL_MODEL=mistral-small-latest
```

### Step 4: Install Promptfoo (for evals)

```bash
npm install -g promptfoo@0.80.0
```

## 📋 How to Run (CLI Commands)

### Test Locally

```bash
# Test with valid input
python src/validate_user.py evals/valid.json

# Test with invalid input
python src/validate_user.py evals/invalid.json

# Test with custom JSON file
python src/validate_user.py path/to/your/file.json
```

### Example Output

**Valid input:**
```json
{
  "is_valid": true,
  "errors": [],
  "warnings": []
}
```

**Invalid input:**
```json
{
  "is_valid": false,
  "errors": [
    "name is required and must be non-empty",
    "email is not a valid email format",
    "country is not a valid ISO 3166-1 alpha-2 code",
    "phone is not in E.164 format"
  ],
  "warnings": [
    "age is below 18"
  ]
}
```

## ✅ Validation Rules

### Errors (Invalid Data)
| Field | Rule |
|-------|------|
| `name` | Required, must be non-empty |
| `email` | Must be valid email format |
| `age` | Must be positive number (> 0) |
| `country` | Must be ISO 3166-1 alpha-2 code (e.g., US, IN) |
| `phone` | Must be E.164 format (e.g., +14155552671) |

### Warnings (Valid but Concerning)
| Condition | Warning |
|-----------|---------|
| Age < 18 | "age is below 18" |
| Name < 3 chars | "name is shorter than 3 characters" |
| Disposable email | Email uses temporary provider |
| Phone/country mismatch | Country code doesn't match country |

## 🧪 How to Run Evals

```bash
# Set API key for Promptfoo (Windows)
set MISTRAL_API_KEY=your_key_here

# Set API key for Promptfoo (Linux/Mac)
export MISTRAL_API_KEY=your_key_here

# Run all 11 test cases
promptfoo eval

# View results in browser
promptfoo view
```

### Eval Output Files

After running `promptfoo eval`, detailed results are saved to:
- `eval-*.json` - Complete test results with LLM responses

## 🔧 Tech Stack

- **Language**: Python 3.10+
- **LLM Provider**: Mistral AI (`mistral-small-latest`)
- **Eval Framework**: Promptfoo
- **No validation libraries** — LLM is the sole validator

