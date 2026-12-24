import { apiRequest } from "./client";
import type { Dataset } from "../../types/dataset";

export async function getDatasets(): Promise<Dataset[]> {
  return apiRequest<Dataset[]>("/datasets/");
}