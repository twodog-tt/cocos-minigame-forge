# Workflow

## New Game

1. Create or inspect a Cocos Creator 3.8.x project.
2. Add `configs/game.config.json`, `configs/scene.prototype.json`, and `configs/monetization.json`.
3. Validate configs with `scripts/validate_config.py`.
4. Create platform service stubs from `templates/cocos-creator-3.8-2d/src/platform/`.
5. Use MCP/editor automation to create the scene hierarchy and attach TypeScript components.
6. Run browser preview first, then WeChat/Douyin builds.

## Existing Game

1. Preserve package name, Cocos version, project settings, asset UUIDs, and existing build profiles.
2. Read current scenes, prefabs, scripts, and configs before editing.
3. Update configs to match the actual scene and monetization behavior.
4. Apply scene changes through MCP or leave manual editor steps in `ops/manual-cocos-steps.md`.
5. Validate web-dev behavior before platform-specific builds.

## Files Agents Should Keep Fresh

- `README.md` - project intent and current status.
- `docs/GAME_DESIGN.md` - game loop, levels, win/fail rules.
- `docs/TECHNICAL_PLAN.md` - Cocos architecture and service boundaries.
- `configs/*.json` - machine-readable source of truth.
- `ops/manual-cocos-steps.md` - only when editor automation is not available.

## Avoid

- Editing Cocos `.scene`, `.prefab`, or `.meta` files by string replacement unless the selected MCP/offline prefab tool explicitly supports it.
- Mixing WeChat and Douyin globals directly into gameplay code.
- Designing ad placements before the core loop is fun without ads.
