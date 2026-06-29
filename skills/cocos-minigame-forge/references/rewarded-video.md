# Rewarded Video

Rewarded video should extend play, not gate first contact.

## Recommended Placements

| Placement | Reward | Notes |
| --- | --- | --- |
| `extra_attempts` | +3 attempts | Best default for short challenge games. |
| `revive_once` | Continue current run once | Only if revive does not trivialize the game. |
| `hint` | Show one hint | Good for puzzle games. |
| `skip_level` | Skip one level | Use after repeated failures. |
| `daily_extra` | Extra daily challenge entry | Good for retention. |

## Required Fallbacks

- Ad unavailable: show a friendly message and keep the current state.
- User closes early: do not grant reward.
- User completes ad: grant exactly once.
- Network error: allow normal retry later.
- Placement disabled in config: hide or disable the button.

## UX Rules

- Show the reward before opening the ad.
- Keep the button text specific: "Watch ad for 3 tries", "Watch ad for hint".
- Do not chain ads automatically.
- Do not ask for an ad on the first failed run.
