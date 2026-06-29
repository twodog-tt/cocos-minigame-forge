# Cocos MCP

Use MCP/editor automation to replace repetitive Cocos Creator drag-and-drop.

## Preferred Capability Shape

- Execute JavaScript in the editor or scene context.
- Inspect scene hierarchy.
- Create nodes and UI controls.
- Attach scripts/components.
- Assign resources.
- Save scenes and prefabs.
- Capture preview screenshots.
- Trigger build or preview commands.

## Adapter Notes

### Funplay Cocos MCP

Use when a running Cocos Creator editor project exposes an HTTP MCP server. Prefer it for scene creation, hierarchy inspection, editor-side JavaScript, and screenshot validation.

### cc-3-8-x-mcp

Use when the project benefits from Cocos Creator 3.8.x tooling plus offline prefab read/write flows. Prefer it for reproducible prefab edits where supported.

### No MCP Available

Keep code and configs complete. Write the missing editor steps to `ops/manual-cocos-steps.md` using concise commands:

```markdown
1. Open `assets/scenes/Main.scene`.
2. Create node `Canvas/HUD/AttemptsLabel`.
3. Attach `AttemptsHud.ts`.
4. Assign label reference from `AttemptsLabel`.
```

## Safety

- Inspect before changing.
- Save snapshots or use git before large scene edits.
- Prefer creating new prefabs over mutating many unrelated nodes.
- Keep manual steps deterministic and short.
