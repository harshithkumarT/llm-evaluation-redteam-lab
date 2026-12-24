
import { apiRequest } from "./client";

import type {
  RedTeamRun,
  RedTeamRunDetail,
} from "../../types/redteam";

export async function getRedTeamRuns(): Promise<RedTeamRun[]> {
  return apiRequest<RedTeamRun[]>("/redteam/runs");
}

export async function getRedTeamRun(
  runId: number
): Promise<RedTeamRunDetail> {
  return apiRequest<RedTeamRunDetail>(
    `/redteam/runs/${runId}`
  );
}
