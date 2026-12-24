import { apiRequest } from "./client";
import type {
  EvaluationRun,
  EvaluationRunDetail,
  CreateEvaluationRequest,
} from "../../types/evaluation";

// Start a new evaluation
export async function createEvaluation(
  payload: CreateEvaluationRequest
): Promise<EvaluationRun> {
  return apiRequest<EvaluationRun>("/evaluations/runs", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

// Get all evaluation runs
export async function getEvaluationRuns(): Promise<EvaluationRun[]> {
  return apiRequest<EvaluationRun[]>("/evaluations/runs");
}

// Get evaluation details
export async function getEvaluationRun(
  runId: number
): Promise<EvaluationRunDetail> {
  return apiRequest<EvaluationRunDetail>(
    `/evaluations/runs/${runId}`
  );
}