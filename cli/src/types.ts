export type ClaudeVerdict = 'BASED' | 'ALPHA' | 'MID' | 'COPE' | 'NGMI' | 'RUG';

export interface MetricScores {
  narrativeCoherence: number;
  hypeVelocity: number;
  chainHealth: number;
  rugRisk: number;
  viralScore: number;
}

export interface VerdictResult {
  verdict: ClaudeVerdict;
  score: number;
  metrics: MetricScores;
  explanation: string;
  contractAddress: string;
}
