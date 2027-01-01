"""Replay JSON responses against a strict example client."""
import argparse
import json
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
    parser.add_argument("response", type=Path)
    args = parser.parse_args()
    try:
        result = replay(json.loads(args.response.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print("FAIL " + result if result else "PASS")
    raise SystemExit(int(result is not None))
