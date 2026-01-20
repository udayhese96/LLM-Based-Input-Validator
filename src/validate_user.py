import sys
import json
from dotenv import load_dotenv
from validator import validate_user

load_dotenv()


def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_user.py <input_json_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    with open(input_file, "r") as f:
        data = json.load(f)

    result = validate_user(data)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
