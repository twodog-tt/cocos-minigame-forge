import type { PlatformAdapter, RewardedVideoResult, SharePayload } from "./PlatformAdapter";

export class WebDevAdapter implements PlatformAdapter {
  readonly kind = "web-dev" as const;

  async showRewardedVideoAd(_placementId: string): Promise<RewardedVideoResult> {
    return { completed: true, message: "web-dev mock reward granted" };
  }

  async share(payload: SharePayload): Promise<void> {
    console.info("[share:web-dev]", payload);
  }

  vibrateShort(): void {
    console.info("[vibrate:web-dev]");
  }

  getStorage<T>(key: string, fallback: T): T {
    const raw = globalThis.localStorage?.getItem(key);
    if (!raw) return fallback;
    try {
      return JSON.parse(raw) as T;
    } catch {
      return fallback;
    }
  }

  setStorage<T>(key: string, value: T): void {
    globalThis.localStorage?.setItem(key, JSON.stringify(value));
  }
}
