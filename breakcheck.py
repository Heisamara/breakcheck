"""Replay JSON responses against a strict example client."""
import argparse
import json
import sys
from enum import Enum
from pathlib import Path


class Status(Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"


def read_user(data):
    if not isinstance(data, dict):
        raise ValueError("expected a user object")
    if type(data.get("id")) is not int:
        raise ValueError("expected integer id")
    if not isinstance(data.get("name"), str):
        raise ValueError("expected string name")
    return data["id"], data["name"], Status(data.get("status"))


def replay(response, client=read_user):
    try:
        client(response)
    except ValueError as error:
        return str(error)
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("response", help="path to a JSON response or - for stdin")
    args = parser.parse_args()
    try:
        if args.response == "-":
            content = sys.stdin.buffer.read().decode("utf-8")
        else:
            content = Path(args.response).read_text(encoding="utf-8")
        result = replay(json.loads(content))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print("FAIL " + result if result else "PASS")
    raise SystemExit(int(result is not None))
