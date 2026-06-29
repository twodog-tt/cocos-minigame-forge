# Platform Adapters

Keep platform calls behind a small interface so gameplay runs in web preview, WeChat, and Douyin.

## Interface

```ts
export interface PlatformAdapter {
  readonly kind: "web-dev" | "wechat" | "douyin";
  showRewardedVideoAd(placementId: string): Promise<RewardedVideoResult>;
  share(payload: SharePayload): Promise<void>;
  vibrateShort(): void;
  getStorage<T>(key: string, fallback: T): T;
  setStorage<T>(key: string, value: T): void;
}
```

## Rules

- Detect platform once during boot.
- Never read `wx` or `tt` globals from gameplay components.
- Provide web-dev mocks for ads, storage, share, and vibration.
- Treat ad failure as normal runtime behavior.
- Keep platform payloads small and serializable.

## Common Services

- `PlatformService` - selects adapter.
- `RewardedAdService` - wraps ad lifecycle and callbacks.
- `GameAttemptsService` - owns attempts, revive, and ad-gated unlocks.
- `ShareService` - creates platform-specific share payloads.
