# Cocos MiniGame Forge

Agent-first workflow kit for building Cocos Creator 3.8+ 2D mini games for WeChat Mini Game and Douyin Mini Game.

This project is not a game engine. It packages a Codex skill, configuration schemas, Cocos TypeScript service templates, and release checklists so an AI coding agent can build small 2D mini games with less manual Cocos editor dragging.

## Goals

- Configuration-first Cocos 2D development.
- WeChat and Douyin mini-game publishing from the start.
- Rewarded video monetization without recharge or paid currency.
- MCP-friendly scene and prefab automation.
- Small-game workflows: physics puzzle, one-tap challenge, daily challenge, sorting, and light roguelike loops.

## Layout

```text
skills/cocos-minigame-forge/   Codex skill
templates/cocos-creator-3.8-2d/ Cocos service templates and sample configs
schemas/                       JSON schema drafts for project configs
workflows/                     Human-readable implementation workflows
checklists/                    Release and compliance checklists
examples/                      Example game briefs
```

## Suggested MCP Backends

- Funplay Cocos MCP for in-editor automation.
- cc-3-8-x-mcp for Cocos 3.8.x automation and offline prefab workflows.

This repository keeps those integrations optional. Game code should depend on platform/service interfaces, not on a specific MCP backend.

## First Milestone

1. Validate configs.
2. Generate a simple Cocos scene from `scene.prototype.json`.
3. Add web-dev, WeChat, and Douyin platform adapters.
4. Add rewarded video attempts service.
5. Ship one playable example.
