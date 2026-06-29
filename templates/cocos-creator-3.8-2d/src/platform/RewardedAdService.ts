import type { PlatformAdapter, RewardedVideoResult } from "./PlatformAdapter";

export class RewardedAdService {
  constructor(private readonly platform: PlatformAdapter) {}

  async requestReward(placementId: string): Promise<RewardedVideoResult> {
    try {
      return await this.platform.showRewardedVideoAd(placementId);
    } catch (error) {
      return {
        completed: false,
        reason: "error",
        message: error instanceof Error ? error.message : String(error)
      };
    }
  }
}
