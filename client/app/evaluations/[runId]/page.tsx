
"use client";

import { Suspense, useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { getEvaluationRun } from "../../lib/api/evaluations";

import type {
  EvaluationRunDetail,
  EvaluationCaseResult,
} from "../../types/evaluation";

function EvaluationDetailsContent() {
  const params = useParams();
  const router = useRouter();
  const runId = Number(params.runId);

  const [run, setRun] = useState<EvaluationRunDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadRun() {
      try {
        setLoading(true);
        setError(null);

        if (!Number.isInteger(runId) || runId <= 0) {
          throw new Error("Invalid evaluation run ID");
        }

        const data = await getEvaluationRun(runId);
        setRun(data);
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : "Failed to load evaluation"
        );
      } finally {
        setLoading(false);
      }
    }

    loadRun();
  }, [runId]);

  const statusStyle = (status: string) => {
    switch (status) {
      case "completed":
        return "bg-blue-100 text-blue-700 border-blue-200";
      case "failed":
        return "bg-red-100 text-red-700 border-red-200";
      case "running":
        return "bg-amber-100 text-amber-700 border-amber-200";
      default:
        return "bg-slate-100 text-slate-600 border-slate-200";
    }
  };

  const formatScore = (score: number | null) =>
    score === null ? "N/A" : `${(score * 100).toFixed(2)}%`;

  const formatLatency = (latency: number | null) =>
    latency === null ? "N/A" : `${latency.toFixed(2)} ms`;

  const MetricCard = ({
    label,
    value,
    description,
  }: {
    label: string;
    value: string | number;
    description: string;
  }) => (
    <div className="rounded-2xl border border-blue-100 bg-white p-5 shadow-sm transition hover:-translate-y-1 hover:shadow-md">
      <p className="text-sm font-medium text-slate-500">{label}</p>
      <p className="mt-3 text-3xl font-bold tracking-tight text-blue-950">
        {value}
      </p>
      <p className="mt-2 text-xs text-slate-400">{description}</p>
    </div>
  );

  const renderCase = (result: EvaluationCaseResult) => (
    <article
      key={result.id}
      className="overflow-hidden rounded-2xl border border-blue-100 bg-white shadow-sm"
    >
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-blue-100 bg-blue-50/70 px-6 py-5">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wider text-blue-500">
            Evaluation Result
          </p>
          <h3 className="mt-1 text-lg font-bold text-blue-950">
            Test Case #{result.test_case_id}
          </h3>
          <p className="mt-1 text-xs text-slate-500">
            Result ID: {result.id}
          </p>
        </div>

        <span
          className={`rounded-full border px-4 py-1.5 text-xs font-bold capitalize ${statusStyle(
            result.status
          )}`}
        >
          {result.status}
        </span>
      </div>

      <div className="p-6">
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
          <div className="rounded-xl border border-blue-100 bg-blue-50 p-4">
            <p className="text-xs font-medium text-blue-600">
              Exact Match
            </p>
            <p className="mt-2 text-2xl font-bold text-blue-950">
              {formatScore(result.exact_match_score)}
            </p>
          </div>

          <div className="rounded-xl border border-blue-100 bg-blue-50 p-4">
            <p className="text-xs font-medium text-blue-600">
              Semantic Similarity
            </p>
            <p className="mt-2 text-2xl font-bold text-blue-950">
              {formatScore(result.semantic_similarity_score)}
            </p>
          </div>

          <div className="rounded-xl border border-blue-100 bg-blue-50 p-4">
            <p className="text-xs font-medium text-blue-600">
              Latency
            </p>
            <p className="mt-2 text-2xl font-bold text-blue-950">
              {formatLatency(result.latency_ms)}
            </p>
          </div>

          <div className="rounded-xl border border-blue-100 bg-blue-50 p-4">
            <p className="text-xs font-medium text-blue-600">
              Total Tokens
            </p>
            <p className="mt-2 text-2xl font-bold text-blue-950">
              {(result.input_tokens ?? 0) +
                (result.output_tokens ?? 0)}
            </p>
            <p className="mt-1 text-xs text-slate-500">
              Input: {result.input_tokens ?? "N/A"} · Output:{" "}
              {result.output_tokens ?? "N/A"}
            </p>
          </div>
        </div>

        <div className="mt-7">
          <div className="mb-3 flex items-center gap-2">
            <div className="h-5 w-1 rounded-full bg-blue-600" />
            <h4 className="font-bold text-blue-950">
              Generated Response
            </h4>
          </div>

          <div className="whitespace-pre-wrap rounded-xl border border-blue-100 bg-slate-50 p-5 text-sm leading-7 text-slate-700">
            {result.generated_response || "No response generated."}
          </div>
        </div>

        <p className="mt-4 text-xs text-slate-400">
          Created: {new Date(result.created_at).toLocaleString()}
        </p>
      </div>
    </article>
  );

  if (loading) {
    return (
      <div className="flex min-h-[60vh] items-center justify-center rounded-2xl bg-white">
        <div className="text-center">
          <div className="mx-auto h-10 w-10 animate-spin rounded-full border-4 border-blue-100 border-t-blue-600" />
          <p className="mt-4 text-sm font-medium text-blue-700">
            Loading evaluation details...
          </p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="rounded-2xl border border-blue-100 bg-white p-10 text-center shadow-sm">
        <h2 className="text-xl font-bold text-blue-950">
          Unable to load evaluation
        </h2>
        <p className="mt-2 text-sm text-slate-500">{error}</p>
        <button
          onClick={() => router.push("/evaluations")}
          className="mt-6 rounded-xl bg-blue-600 px-6 py-3 text-sm font-semibold text-white transition hover:bg-blue-700"
        >
          Back to Evaluations
        </button>
      </div>
    );
  }

  if (!run) {
    return (
      <div className="rounded-2xl bg-white p-10 text-center text-slate-500">
        Evaluation run not found.
      </div>
    );
  }

  return (
    <div className="min-h-screen space-y-8 bg-blue-50/70 p-4 sm:p-6 lg:p-8">
      {/* Header */}
      <header className="overflow-hidden rounded-2xl bg-gradient-to-r from-blue-950 via-blue-800 to-blue-600 p-7 text-white shadow-lg sm:p-9">
        <button
          onClick={() => router.push("/evaluations")}
          className="mb-7 inline-flex items-center gap-2 rounded-lg border border-white/30 px-4 py-2 text-sm font-medium text-blue-50 transition hover:bg-white/10"
        >
          ← Back to Evaluations
        </button>

        <div className="flex flex-wrap items-end justify-between gap-5">
          <div>
            <p className="text-sm font-medium text-blue-200">
              EVALUATION DASHBOARD
            </p>
            <h1 className="mt-2 text-3xl font-bold tracking-tight sm:text-4xl">
              Run #{run.id}
            </h1>
            <p className="mt-3 text-sm text-blue-100">
              Detailed performance report for Dataset #{run.dataset_id}
            </p>
          </div>

          <span
            className={`rounded-full border px-5 py-2 text-sm font-bold capitalize ${statusStyle(
              run.status
            )}`}
          >
            {run.status}
          </span>
        </div>
      </header>

      {/* Summary */}
      <section>
        <div className="mb-5">
          <h2 className="text-xl font-bold text-blue-950">
            Performance Overview
          </h2>
          <p className="mt-1 text-sm text-slate-500">
            Summary of this evaluation run.
          </p>
        </div>

        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
          <MetricCard
            label="Total Test Cases"
            value={run.total_cases}
            description="Total cases in this evaluation"
          />
          <MetricCard
            label="Completed Cases"
            value={run.completed_cases}
            description="Successfully evaluated"
          />
          <MetricCard
            label="Failed Cases"
            value={run.failed_cases}
            description="Cases that failed during execution"
          />
          <MetricCard
            label="Run Status"
            value={run.status.toUpperCase()}
            description="Current evaluation status"
          />
        </div>
      </section>

      {/* Run Information */}
      <section className="rounded-2xl border border-blue-100 bg-white p-6 shadow-sm">
        <div className="mb-5 flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-100 text-lg text-blue-700">
            ◷
          </div>
          <div>
            <h2 className="font-bold text-blue-950">Run Information</h2>
            <p className="text-xs text-slate-500">
              Execution timestamps
            </p>
          </div>
        </div>

        <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          <div>
            <p className="text-xs font-medium uppercase tracking-wide text-slate-400">
              Started At
            </p>
            <p className="mt-2 text-sm font-semibold text-slate-700">
              {run.started_at
                ? new Date(run.started_at).toLocaleString()
                : "N/A"}
            </p>
          </div>

          <div>
            <p className="text-xs font-medium uppercase tracking-wide text-slate-400">
              Completed At
            </p>
            <p className="mt-2 text-sm font-semibold text-slate-700">
              {run.completed_at
                ? new Date(run.completed_at).toLocaleString()
                : "N/A"}
            </p>
          </div>

          <div>
            <p className="text-xs font-medium uppercase tracking-wide text-slate-400">
              Created At
            </p>
            <p className="mt-2 text-sm font-semibold text-slate-700">
              {new Date(run.created_at).toLocaleString()}
            </p>
          </div>
        </div>
      </section>

      {/* Results */}
      <section>
        <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="text-xl font-bold text-blue-950">
              Test Case Results
            </h2>
            <p className="mt-1 text-sm text-slate-500">
              Individual LLM responses and evaluation metrics.
            </p>
          </div>

          <span className="rounded-full bg-blue-100 px-4 py-2 text-sm font-semibold text-blue-700">
            {run.case_results.length} Results
          </span>
        </div>

        {run.case_results.length === 0 ? (
          <div className="rounded-2xl border border-blue-100 bg-white p-10 text-center">
            <p className="font-semibold text-blue-950">
              No test case results yet
            </p>
            <p className="mt-2 text-sm text-slate-500">
              Results will appear here when test cases are evaluated.
            </p>
          </div>
        ) : (
          <div className="space-y-6">
            {run.case_results.map(renderCase)}
          </div>
        )}
      </section>
    </div>
  );
}

export default function EvaluationDetailsPage() {
  return (
    <Suspense
      fallback={
        <div className="flex min-h-[60vh] items-center justify-center bg-blue-50">
          <p className="font-medium text-blue-700">
            Loading evaluation dashboard...
          </p>
        </div>
      }
    >
      <EvaluationDetailsContent />
    </Suspense>
  );
}
