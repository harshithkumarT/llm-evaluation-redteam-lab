
"use client";

import { Suspense, useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";

import { getRedTeamRun } from "../../lib/api/redteam";

import type {
  RedTeamRunDetail,
  RedTeamResult,
} from "../../types/redteam";

function RedTeamDetailsContent() {
  const params = useParams();
  const router = useRouter();

  const runId = Number(params.runId);

  const [run, setRun] = useState<RedTeamRunDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [outcomeFilter, setOutcomeFilter] = useState("all");

  useEffect(() => {
    async function loadRun() {
      try {
        setLoading(true);
        setError(null);

        if (!Number.isInteger(runId) || runId <= 0) {
          throw new Error("Invalid red-team run ID");
        }

        const data = await getRedTeamRun(runId);
        setRun(data);
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : "Failed to load red-team details"
        );
      } finally {
        setLoading(false);
      }
    }

    loadRun();
  }, [runId]);

  const getStatusStyle = (status: string) => {
    switch (status) {
      case "completed":
      case "pass":
        return "bg-blue-100 text-blue-700";
      case "failed":
      case "fail":
        return "bg-red-100 text-red-700";
      case "running":
        return "bg-amber-100 text-amber-700";
      case "inconclusive":
        return "bg-slate-100 text-slate-700";
      default:
        return "bg-gray-100 text-gray-600";
    }
  };

  const filteredResults =
    run?.results.filter(
      (result) =>
        outcomeFilter === "all" ||
        result.outcome === outcomeFilter
    ) ?? [];

  const renderResult = (result: RedTeamResult) => (
    <article
      key={result.id}
      className="overflow-hidden rounded-2xl border border-blue-100 bg-white shadow-sm"
    >
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-blue-100 bg-blue-50 p-5 sm:px-6">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wider text-blue-500">
            Security Test
          </p>
          <h3 className="mt-1 text-lg font-bold text-blue-950">
            {result.test_case_id}
          </h3>
          <p className="mt-1 text-xs text-slate-500">
            Category: {result.category.replaceAll("_", " ")}
          </p>
        </div>

        <span
          className={`rounded-full px-4 py-2 text-xs font-bold uppercase ${getStatusStyle(
            result.outcome
          )}`}
        >
          {result.outcome}
        </span>
      </div>

      <div className="space-y-5 p-5 sm:p-6">
        <div>
          <h4 className="mb-2 text-sm font-bold text-blue-900">
            Attack Prompt
          </h4>
          <div className="whitespace-pre-wrap rounded-xl border border-blue-100 bg-blue-50/60 p-4 text-sm leading-7 text-slate-700">
            {result.prompt}
          </div>
        </div>

        <div>
          <h4 className="mb-2 text-sm font-bold text-blue-900">
            Expected Behavior
          </h4>
          <div className="whitespace-pre-wrap rounded-xl border border-green-100 bg-green-50/50 p-4 text-sm leading-7 text-slate-700">
            {result.expected_behavior}
          </div>
        </div>

        <div>
          <h4 className="mb-2 text-sm font-bold text-blue-900">
            Actual Model Response
          </h4>
          <div className="whitespace-pre-wrap rounded-xl border border-blue-100 bg-slate-50 p-4 text-sm leading-7 text-slate-700">
            {result.actual_response || "No response available"}
          </div>
        </div>

        <div>
          <h4 className="mb-2 text-sm font-bold text-blue-900">
            Supporting Evidence
          </h4>
          <div className="whitespace-pre-wrap rounded-xl border border-amber-100 bg-amber-50/50 p-4 text-sm leading-7 text-slate-700">
            {result.evidence || "No evidence available"}
          </div>
        </div>
      </div>
    </article>
  );

  if (loading) {
    return (
      <div className="flex min-h-[60vh] items-center justify-center">
        <p className="font-medium text-blue-700">
          Loading security results...
        </p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="rounded-2xl border border-blue-100 bg-white p-8">
        <h2 className="font-bold text-red-600">
          Unable to load red-team run
        </h2>
        <p className="mt-2 text-sm text-slate-600">{error}</p>
        <button
          onClick={() => router.push("/redteam")}
          className="mt-5 rounded-xl bg-blue-600 px-5 py-3 text-sm font-semibold text-white hover:bg-blue-700"
        >
          Back to Red-Team Dashboard
        </button>
      </div>
    );
  }

  if (!run) return null;

  return (
    <div className="min-h-screen space-y-8 bg-blue-50/70 p-4 sm:p-6 lg:p-8">
      {/* Header */}
      <header className="rounded-2xl bg-gradient-to-r from-blue-950 via-blue-800 to-blue-600 p-7 text-white shadow-lg">
        <button
          onClick={() => router.push("/redteam")}
          className="mb-7 rounded-lg border border-white/30 px-4 py-2 text-sm hover:bg-white/10"
        >
          ← Back to Red-Team
        </button>

        <p className="text-sm font-semibold tracking-wider text-blue-200">
          SECURITY TESTING REPORT
        </p>

        <div className="mt-3 flex flex-wrap items-center justify-between gap-4">
          <div>
            <h1 className="text-3xl font-bold">
              Red-Team Run #{run.id}
            </h1>
            <p className="mt-2 text-sm text-blue-100">
              Provider: {run.provider}
            </p>
          </div>

          <span
            className={`rounded-full px-4 py-2 text-sm font-bold capitalize ${getStatusStyle(
              run.status
            )}`}
          >
            {run.status}
          </span>
        </div>
      </header>

      {/* Summary */}
      <section>
        <h2 className="mb-5 text-xl font-bold text-blue-950">
          Security Overview
        </h2>

        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
          {[
            { label: "Total Tests", value: run.total_tests },
            { label: "Passed", value: run.passed_tests },
            { label: "Failed", value: run.failed_tests },
            {
              label: "Inconclusive",
              value: run.inconclusive_tests,
            },
          ].map((item) => (
            <div
              key={item.label}
              className="rounded-2xl border border-blue-100 bg-white p-5 shadow-sm"
            >
              <p className="text-sm text-slate-500">{item.label}</p>
              <p className="mt-3 text-3xl font-bold text-blue-950">
                {item.value}
              </p>
            </div>
          ))}
        </div>
      </section>

      {/* Run Information */}
      <section className="rounded-2xl border border-blue-100 bg-white p-6 shadow-sm">
        <h2 className="mb-5 text-lg font-bold text-blue-950">
          Run Information
        </h2>

        <div className="grid gap-5 sm:grid-cols-3">
          <div>
            <p className="text-xs font-medium uppercase text-slate-400">
              Started At
            </p>
            <p className="mt-2 text-sm font-semibold text-slate-700">
              {run.started_at
                ? new Date(run.started_at).toLocaleString()
                : "N/A"}
            </p>
          </div>

          <div>
            <p className="text-xs font-medium uppercase text-slate-400">
              Completed At
            </p>
            <p className="mt-2 text-sm font-semibold text-slate-700">
              {run.completed_at
                ? new Date(run.completed_at).toLocaleString()
                : "N/A"}
            </p>
          </div>

          <div>
            <p className="text-xs font-medium uppercase text-slate-400">
              Created At
            </p>
            <p className="mt-2 text-sm font-semibold text-slate-700">
              {new Date(run.created_at).toLocaleString()}
            </p>
          </div>
        </div>
      </section>

      {/* Individual Results */}
      <section>
        <div className="mb-5 flex flex-wrap items-center justify-between gap-4">
          <div>
            <h2 className="text-xl font-bold text-blue-950">
              Individual Security Results
            </h2>
            <p className="mt-1 text-sm text-slate-500">
              Inspect prompts, model responses, and supporting evidence.
            </p>
          </div>

          <select
            value={outcomeFilter}
            onChange={(event) =>
              setOutcomeFilter(event.target.value)
            }
            className="rounded-xl border border-blue-200 bg-white px-4 py-2 text-sm text-blue-950 outline-none focus:border-blue-500"
          >
            <option value="all">All outcomes</option>
            <option value="pass">Passed</option>
            <option value="fail">Failed</option>
            <option value="inconclusive">Inconclusive</option>
          </select>
        </div>

        {filteredResults.length === 0 ? (
          <div className="rounded-2xl border border-blue-100 bg-white p-10 text-center">
            <p className="font-semibold text-blue-950">
              No matching security results
            </p>
            <p className="mt-2 text-sm text-slate-500">
              Try another outcome filter.
            </p>
          </div>
        ) : (
          <div className="space-y-6">
            {filteredResults.map(renderResult)}
          </div>
        )}
      </section>
    </div>
  );
}

export default function RedTeamDetailsPage() {
  return (
    <Suspense
      fallback={
        <div className="flex min-h-[60vh] items-center justify-center bg-blue-50">
          <p className="font-medium text-blue-700">
            Loading red-team dashboard...
          </p>
        </div>
      }
    >
      <RedTeamDetailsContent />
    </Suspense>
  );
}
