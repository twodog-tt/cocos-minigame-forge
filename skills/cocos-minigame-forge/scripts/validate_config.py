#!/usr/bin/env python3
"""Validate Cocos MiniGame Forge config files without external dependencies."""

from __future__ import annotations

import json
import sys
from pathlib import Path


REQUIRED = {
    "game.config.json": ["title", "slug", "orientation", "platforms", "cocos"],
    "scene.prototype.json": ["scene", "nodes"],
    "monetization.json": ["mode", "rewardedVideo"],
}


def load_json(path: Path) -> dict:
    try:
        data = json.loads(path.read_text())
    except FileNotFoundError:
        raise ValueError(f"missing {path}")
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: invalid JSON at line {exc.lineno}: {exc.msg}")
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected object")
    return data


def validate_required(path: Path, data: dict) -> list[str]:
    errors: list[str] = []
    for key in REQUIRED[path.name]:
        if key not in data:
            errors.append(f"{path}: missing required key '{key}'")
    return errors


def validate_game(path: Path, data: dict) -> list[str]:
    errors = validate_required(path, data)
    if data.get("orientation") not in {"portrait", "landscape"}:
        errors.append(f"{path}: orientation must be portrait or landscape")
    platforms = data.get("platforms")
    if not isinstance(platforms, list) or not platforms:
        errors.append(f"{path}: platforms must be a non-empty array")
    else:
        allowed = {"web-dev", "wechat", "douyin"}
        unknown = [item for item in platforms if item not in allowed]
        if unknown:
            errors.append(f"{path}: unknown platforms: {', '.join(map(str, unknown))}")
    return errors


def validate_scene(path: Path, data: dict) -> list[str]:
    errors = validate_required(path, data)
    nodes = data.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        errors.append(f"{path}: nodes must be a non-empty array")
    return errors


def validate_monetization(path: Path, data: dict) -> list[str]:
    errors = validate_required(path, data)
    if data.get("mode") != "rewarded-video-only":
        errors.append(f"{path}: mode must be rewarded-video-only")
    rewarded = data.get("rewardedVideo")
    if not isinstance(rewarded, dict):
        errors.append(f"{path}: rewardedVideo must be an object")
    return errors


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path("configs")
    validators = {
        "game.config.json": validate_game,
        "scene.prototype.json": validate_scene,
        "monetization.json": validate_monetization,
    }

    errors: list[str] = []
    for filename, validator in validators.items():
        path = root / filename
        try:
            data = load_json(path)
            errors.extend(validator(path, data))
        except ValueError as exc:
            errors.append(str(exc))

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"OK: validated configs in {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
