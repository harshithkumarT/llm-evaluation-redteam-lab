
"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

import { getRedTeamRuns } from "../lib/api/redteam";
import type { RedTeamRun } from "../types/redteam";

export default function RedTeamPage() {
  const [runs, setRuns] = useState<RedTeamRun[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [filter, setFilter] = useState("all");

  async function loadRuns() {
    try {
      setLoading(true);
      setError(null);

      const data = await getRedTeamRuns();
      setRuns(data);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Failed to load red-team runs"
      );
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadRuns();
  }, []);

  const getStatusStyle = (status: string) => {
    switch (status) {
      case "completed":
        return "bg-blue-100 text-blue-700";
      case "failed":
        return "bg-red-100 text-red-700";
      case "running":
        return "bg-amber-100 text-amber-700";
      default:
        return "bg-slate-100 text-slate-600";
    }
  };

  const filteredRuns =
    filter === "all"
      ? runs
      : runs.filter((run) => run.status === filter);

  const totalTests = runs.reduce(
    (sum, run) => sum + run.total_tests,
    0
  );

  const totalPassed = runs.reduce(
    (sum, run) => sum + run.passed_tests,
    0
  );

  const totalFailed = runs.reduce(
    (sum, run) => sum + run.failed_tests,
    0
  );

  const totalInconclusive = runs.reduce(
    (sum, run) => sum + run.inconclusive_tests,
    0
  );

  const SummaryCard = ({
    title,
    value,
    description,
  }: {
    title: string;
    value: number;
    description: string;
  }) => (
    <div className="rounded-2xl border border-blue-100 bg-white p-5 shadow-sm">
      <p className="text-sm font-medium text-slate-500">{title}</p>
      <p className="mt-3 text-3xl font-bold text-blue-950">
        {value}
      </p>
      <p className="mt-2 text-xs text-slate-400">{description}</p>
    </div>
  );

  return (
    <div className="min-h-screen space-y-8 bg-blue-50/70 p-4 sm:p-6 lg:p-8">
      {/* Header */}
      <header className="rounded-2xl bg-gradient-to-r from-blue-950 via-blue-800 to-blue-600 p-7 text-white shadow-lg sm:p-9">
        <p className="text-sm font-semibold tracking-wider text-blue-200">
          SECURITY TESTING
        </p>

        <div className="mt-3 flex flex-wrap items-center justify-between gap-5">
          <div>
            <h1 className="text-3xl font-bold sm:text-4xl">
              Red-Team Dashboard
            </h1>
            <p className="mt-3 text-sm text-blue-100">
              Inspect LLM security tests, outcomes, and evidence.
            </p>
          </div>

          <button
            onClick={loadRuns}
            disabled={loading}
            className="rounded-xl border border-white/30 px-5 py-3 text-sm font-semibold text-white transition hover:bg-white/10 disabled:opacity-50"
          >
            {loading ? "Refreshing..." : "↻ Refresh Runs"}
          </button>
        </div>
      </header>

      {/* Summary */}
      <section>
        <h2 className="mb-5 text-xl font-bold text-blue-950">
          Security Overview
        </h2>

        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
          <SummaryCard
            title="Total Tests"
            value={totalTests}
            description="Across all recorded runs"
          />

          <SummaryCard
            title="Passed Tests"
            value={totalPassed}
            description="Tests that passed security checks"
          />

          <SummaryCard
            title="Failed Tests"
            value={totalFailed}
            description="Tests that failed security checks"
          />

          <SummaryCard
            title="Inconclusive"
            value={totalInconclusive}
            description="Tests without a conclusive outcome"
          />
        </div>
      </section>

      {/* Run History */}
      <section className="overflow-hidden rounded-2xl border border-blue-100 bg-white shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-4 border-b border-blue-100 p-6">
          <div>
            <h2 className="text-xl font-bold text-blue-950">
              Red-Team Run History
            </h2>
            <p className="mt-1 text-sm text-slate-500">
              Review previous security test executions.
            </p>
          </div>

          <select
            value={filter}
            onChange={(event) => setFilter(event.target.value)}
            className="rounded-xl border border-blue-200 bg-white px-4 py-2 text-sm text-blue-950 outline-none focus:border-blue-500"
          >
            <option value="all">All statuses</option>
            <option value="completed">Completed</option>
            <option value="running">Running</option>
            <option value="failed">Failed</option>
            <option value="pending">Pending</option>
          </select>
        </div>

        {loading ? (
          <div className="p-12 text-center text-blue-700">
            Loading red-team runs...
          </div>
        ) : error ? (
          <div className="p-8 text-center">
            <p className="font-semibold text-red-600">{error}</p>
            <button
              onClick={loadRuns}
              className="mt-4 rounded-lg bg-blue-600 px-5 py-2 text-sm font-semibold text-white hover:bg-blue-700"
            >
              Try Again
            </button>
          </div>
        ) : filteredRuns.length === 0 ? (
          <div className="p-12 text-center">
            <h3 className="font-semibold text-blue-950">
              No red-team runs found
            </h3>
            <p className="mt-2 text-sm text-slate-500">
              {runs.length === 0
                ? "Start a red-team run to see results here."
                : "No runs match the selected status."}
            </p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full min-w-[850px] text-left text-sm">
              <thead className="bg-blue-50 text-xs uppercase tracking-wide text-blue-700">
                <tr>
                  <th className="px-6 py-4">Run ID</th>
                  <th className="px-6 py-4">Provider</th>
                  <th className="px-6 py-4">Total Tests</th>
                  <th className="px-6 py-4">Passed</th>
                  <th className="px-6 py-4">Failed</th>
                  <th className="px-6 py-4">Inconclusive</th>
                  <th className="px-6 py-4">Status</th>
                  <th className="px-6 py-4">Action</th>
                </tr>
              </thead>

              <tbody className="divide-y divide-blue-50">
                {filteredRuns.map((run) => (
                  <tr
                    key={run.id}
                    className="transition hover:bg-blue-50/50"
                  >
                    <td className="px-6 py-5 font-bold text-blue-950">
                      #{run.id}
                    </td>

                    <td className="px-6 py-5 capitalize text-slate-700">
                      {run.provider}
                    </td>

                    <td className="px-6 py-5 font-medium text-slate-700">
                      {run.total_tests}
                    </td>

                    <td className="px-6 py-5 font-semibold text-blue-700">
                      {run.passed_tests}
                    </td>

                    <td className="px-6 py-5 font-semibold text-red-600">
                      {run.failed_tests}
                    </td>

                    <td className="px-6 py-5 font-semibold text-amber-600">
                      {run.inconclusive_tests}
                    </td>

                    <td className="px-6 py-5">
                      <span
                        className={`rounded-full px-3 py-1.5 text-xs font-bold capitalize ${getStatusStyle(
                          run.status
                        )}`}
                      >
                        {run.status}
                      </span>
                    </td>

                    <td className="px-6 py-5">
                      <Link
                        href={`/redteam/${run.id}`}
                        className="font-semibold text-blue-600 hover:text-blue-800"
                      >
                        View Details →
                      </Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}
