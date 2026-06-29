# Release

Use this before preparing WeChat or Douyin builds.

## Cross-Platform Checks

- Portrait orientation confirmed.
- Safe area tested on narrow and tall screens.
- First playable action appears quickly.
- No paid recharge, paid currency, or unsupported payment flow.
- Rewarded video has failure and early-close handling.
- Share copy and image are platform-appropriate.
- Package size and remote assets are reviewed.
- Privacy and user data usage are documented.

## WeChat Mini Game

- Build target configured for WeChat Mini Game.
- AppId and project settings are not committed if private.
- Rewarded video placement id is configured outside gameplay code.
- Local storage keys are namespaced.
- Share entry points are tested.

## Douyin Mini Game

- Build target configured for ByteDance/Douyin Mini Game.
- Rewarded video placement id is configured outside gameplay code.
- Share or video-oriented promotion hooks are tested where available.
- Ad failure is tested because fill and load are not guaranteed.

## Handoff Evidence

Record:

- Cocos Creator version.
- Build target and output path.
- Config files used.
- Screenshots or preview notes.
- Known platform blockers.
