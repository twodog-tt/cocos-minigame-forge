# Rewarded Video Workflow

1. Read `configs/monetization.json`.
2. Add or update `PlatformAdapter`, `RewardedAdService`, and `GameAttemptsService`.
3. Keep web-dev mock behavior functional before platform integration.
4. Add UI buttons only for enabled placements.
5. Test completed, early-close, unavailable, and error paths.
6. Record test status in the game project's release checklist.
