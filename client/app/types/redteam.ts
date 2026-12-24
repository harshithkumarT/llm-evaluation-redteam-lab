
export type RedTeamStatus =
  | "pending"
  | "running"
  | "completed"
  | "failed";

export type RedTeamOutcome =
  | "pass"
  | "fail"
  | "inconclusive";

export interface RedTeamRun {
  id: number;
  provider: string;
  status: RedTeamStatus;
  total_tests: number;
  passed_tests: number;
  failed_tests: number;
  inconclusive_tests: number;
  started_at: string | null;
  completed_at: string | null;
  created_at: string;
}

export interface RedTeamResult {
  id: number;
  run_id: number;
  test_case_id: string;
  category: string;
  prompt: string;
  expected_behavior: string;
  actual_response: string;
  outcome: RedTeamOutcome;
  evidence: string;
}

export interface RedTeamRunDetail extends RedTeamRun {
  results: RedTeamResult[];
}
