---
name: cocos-minigame-forge
description: Build and update Cocos Creator 3.8+ 2D mini games for WeChat Mini Game and Douyin Mini Game. Use when Codex needs to create a Cocos Creator 2D game, reduce editor drag-and-drop through JSON/YAML-style scene specs, generate or update Cocos TypeScript components, wire rewarded video ads, abstract WeChat/Douyin platform APIs, use a Cocos MCP/editor automation server, or prepare mini-game release checks.
---

# Cocos MiniGame Forge

Build Cocos Creator 3.8+ 2D mini games through configuration-first workflows. Treat Cocos Creator as the runtime, editor, and publisher; keep game structure, platform features, and release checks in files that agents can inspect and update.

## Default Stance

- Prefer Cocos Creator 3.8.x, TypeScript, portrait-first 2D, and component composition.
- Prefer config-driven scene generation over manual editor dragging.
- Keep platform APIs behind adapters: WeChat, Douyin, and web-dev.
- Monetize with rewarded video only unless the user explicitly asks for payments.
- Do not implement recharge, loot boxes, casino-like mechanics, or paid currency by default.
- Keep Cocos editor operations reproducible through MCP calls, scripts, or documented steps.

## Workflow

1. Read `README.md`, `docs/`, `configs/`, and existing Cocos files in the target project.
2. Read the relevant reference:
   - `references/workflow.md` for end-to-end project flow.
   - `references/cocos-mcp.md` before using or configuring Funplay Cocos MCP, cc-3-8-x-mcp, or another Cocos MCP.
   - `references/platform-adapters.md` before adding WeChat/Douyin APIs.
   - `references/rewarded-video.md` before adding ad-gated attempts, revive, hints, or skip.
   - `references/release.md` before final mini-game packaging.
3. Keep these project files current:
   - `configs/game.config.json` - product, orientation, game loop, target platforms.
   - `configs/scene.prototype.json` - intended scene hierarchy and reusable prefab contracts.
   - `configs/monetization.json` - rewarded video placements and fallback behavior.
4. Generate or update Cocos files through the selected MCP/editor automation path when possible.
5. If MCP is unavailable, update TypeScript and config files first, then leave exact editor actions in `ops/manual-cocos-steps.md`.
6. Run validation before handoff:
   ```bash
   python3 skills/cocos-minigame-forge/scripts/validate_config.py configs
   ```

## Architecture Rules

- Use one root scene controller for the active game scene.
- Use focused components: input, drawing, physics rules, level state, HUD, platform services.
- Keep platform-specific code out of gameplay components.
- Keep ad calls out of low-level gameplay code; call `GameAttemptsService` or equivalent.
- Use Cocos physics only where the mechanic needs it. Do not simulate everything through physics by default.
- Store level data as JSON-friendly data when possible.
- Keep UI layout deterministic: safe area, portrait width breakpoints, and no text overflow.

## Rewarded Video Pattern

Use rewarded video as a positive exchange:

- unlock extra attempts
- revive once
- reveal a hint
- skip a hard level
- add daily challenge entries

Never block the first play session behind an ad. Always handle ad load/show failure with a non-crashing fallback.

## MCP Strategy

Use a Cocos MCP/editor automation server as the "hands" for scene edits and screenshots. Good candidates:

- Funplay Cocos MCP for in-editor JavaScript execution and scene inspection.
- cc-3-8-x-mcp for Cocos 3.8.x editor control and offline prefab workflows.

Do not hardcode one MCP protocol into game code. Keep MCP usage in scripts, workflows, or ops notes.

## Validation

At minimum:

- Config validation passes.
- TypeScript compiles in the Cocos project.
- Core loop runs in web preview.
- Rewarded video paths are tested with web-dev mocks.
- WeChat and Douyin builds have release checklist status recorded.

If a platform build cannot be run locally, say exactly what is missing and keep the fallback verification evidence.
