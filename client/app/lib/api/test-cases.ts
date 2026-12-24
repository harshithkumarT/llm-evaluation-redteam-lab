import { apiRequest } from "./client";
import type { TestCase } from "../../types/test-case";

export async function getDatasetTestCases(
  datasetId: number
): Promise<TestCase[]> {
  return apiRequest<TestCase[]>(
    `/datasets/${datasetId}/test-cases/`
  );
}