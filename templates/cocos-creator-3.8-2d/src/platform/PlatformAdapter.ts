export interface RewardedVideoResult {
  completed: boolean;
  reason?: "closed" | "unavailable" | "error";
  message?: string;
}

export interface SharePayload {
  title: string;
  imageUrl?: string;
  query?: Record<string, string>;
}

export interface PlatformAdapter {
  readonly kind: "web-dev" | "wechat" | "douyin";
  showRewardedVideoAd(placementId: string): Promise<RewardedVideoResult>;
  share(payload: SharePayload): Promise<void>;
  vibrateShort(): void;
  getStorage<T>(key: string, fallback: T): T;
  setStorage<T>(key: string, value: T): void;
}
