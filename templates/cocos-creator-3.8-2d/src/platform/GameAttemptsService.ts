import { RewardedAdService } from "./RewardedAdService";

export class GameAttemptsService {
  private attempts: number;

  constructor(
    private readonly ads: RewardedAdService,
    initialAttempts = 5
  ) {
    this.attempts = initialAttempts;
  }

  get remaining(): number {
    return this.attempts;
  }

  consumeAttempt(): boolean {
    if (this.attempts <= 0) return false;
    this.attempts -= 1;
    return true;
  }

  async watchAdForAttempts(amount = 3): Promise<boolean> {
    const result = await this.ads.requestReward("extra_attempts");
    if (!result.completed) return false;
    this.attempts += amount;
    return true;
  }
}
