export type EvaluationStatus =
  | "pending"
  | "running"
  | "completed"
  | "failed";

export interface EvaluationCaseResult {
  id: number;
  test_case_id: number;
  generated_response: string | null;
  exact_match_score: number | null;
  semantic_similarity_score: number | null;
  latency_ms: number | null;
  input_tokens: number | null;
  output_tokens: number | null;
  status: EvaluationStatus;
  created_at: string;
}

export interface EvaluationRun {
  id: number;
  dataset_id: number;
  status: EvaluationStatus;
  total_cases: number;
  completed_cases: number;
  failed_cases: number;
  started_at: string | null;
  completed_at: string | null;
  created_at: string;
}

export interface EvaluationRunDetail extends EvaluationRun {
  case_results: EvaluationCaseResult[];
}

export interface CreateEvaluationRequest {
  dataset_id: number;
  provider: "gemini";
}