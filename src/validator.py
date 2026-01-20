import json
import re
from pathlib import Path
from llm_client import call_llm

PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "user_validator.txt"
MAX_RETRIES = 3


def extract_json(text):
    json_match = re.search(r'```(?:json)?\s*([\s\S]*?)\s*```', text)
    if json_match:
        return json_match.group(1).strip()
    return text.strip()


def validate_user(input_data):
    base_prompt = PROMPT_PATH.read_text()

    full_prompt = f"""{base_prompt}

User input to validate:
{json.dumps(input_data, indent=2)}
"""

    last_error = None
    
    for attempt in range(MAX_RETRIES):
        try:
            raw_output = call_llm(full_prompt)
            cleaned_output = extract_json(raw_output)
            result = json.loads(cleaned_output)
            
            if not isinstance(result.get("is_valid"), bool):
                raise ValueError("is_valid must be a boolean")
            if not isinstance(result.get("errors"), list):
                raise ValueError("errors must be an array")
            if not isinstance(result.get("warnings"), list):
                raise ValueError("warnings must be an array")
            
            return {
                "is_valid": result["is_valid"],
                "errors": result["errors"],
                "warnings": result["warnings"]
            }
            
        except (json.JSONDecodeError, ValueError, KeyError) as e:
            last_error = e
            continue
    
    raise RuntimeError(f"LLM returned invalid output after {MAX_RETRIES} attempts: {last_error}")
