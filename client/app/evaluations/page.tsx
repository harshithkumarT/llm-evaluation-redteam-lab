"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

import { getDatasets } from "../lib/api/datasets";
import {
  createEvaluation,
  getEvaluationRuns,
} from "../lib/api/evaluations";

import type { Dataset } from "../types/dataset";
import type { EvaluationRun } from "../types/evaluation";

export default function EvaluationsPage() {
  const [datasets, setDatasets] = useState<Dataset[]>([]);
  const [runs, setRuns] = useState<EvaluationRun[]>([]);
  const [selectedDataset, setSelectedDataset] = useState("");
  const [loading, setLoading] = useState(true);
  const [starting, setStarting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        setError(null);

        const [datasetData, runData] = await Promise.all([
          getDatasets(),
          getEvaluationRuns(),
        ]);

        setDatasets(datasetData);
        setRuns(runData);

        if (datasetData.length > 0) {
          setSelectedDataset(String(datasetData[0].id));
        }
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : "Failed to load evaluation data"
        );
      } finally {
        setLoading(false);
      }
    }

    loadData();
  }, []);

  async function handleStartEvaluation() {
    if (!selectedDataset) {
      setError("Please select a dataset.");
      return;
    }

    try {
      setStarting(true);
      setError(null);

      const newRun = await createEvaluation({
        dataset_id: Number(selectedDataset),
        provider: "gemini",
      });

      setRuns((previousRuns) => [
        newRun,
        ...previousRuns.filter((run) => run.id !== newRun.id),
      ]);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Failed to start evaluation"
      );
    } finally {
      setStarting(false);
    }
  }

  if (loading) {
    return (
      <div className="flex min-h-64 items-center justify-center">
        <p className="text-sm text-gray-500">
          Loading evaluation dashboard...
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      {/* Page heading */}
      <div>
        <h1 className="text-2xl font-bold text-blue-700">
          Evaluations
        </h1>
        <p className="mt-1 text-sm text-gray-500">
          Run and monitor your LLM evaluations.
        </p>
      </div>

      {/* Error message */}
      {error && (
        <div className="flex items-center justify-between rounded-lg border border-red-200 bg-red-50 p-4">
          <p className="text-sm text-red-700">{error}</p>

          <button
            onClick={() => setError(null)}
            className="text-sm font-medium text-red-700 hover:text-red-900"
          >
            Dismiss
          </button>
        </div>
      )}

      {/* Start evaluation */}
      <section className="rounded-xl border border-blue-100 bg-white p-6 shadow-sm">
        <div>
          <h2 className="text-lg font-semibold text-gray-900">
            Start New Evaluation
          </h2>
          <p className="mt-1 text-sm text-gray-500">
            Select a dataset and evaluate its test cases using Gemini.
          </p>
        </div>

        <div className="mt-6 grid gap-5 md:grid-cols-2">
          {/* Dataset selection */}
          <div>
            <label
              htmlFor="dataset"
              className="mb-2 block text-sm font-medium text-gray-700"
            >
              Select Dataset
            </label>

            <select
              id="dataset"
              value={selectedDataset}
              onChange={(event) =>
                setSelectedDataset(event.target.value)
              }
              disabled={starting || datasets.length === 0}
              className="w-full rounded-lg border border-blue-200 bg-white px-4 py-3 text-sm outline-none focus:border-blue-500 disabled:bg-gray-100"
            >
              {datasets.length === 0 ? (
                <option value="">No datasets available</option>
              ) : (
                datasets.map((dataset) => (
                  <option key={dataset.id} value={dataset.id}>
                    {dataset.name}
                  </option>
                ))
              )}
            </select>
          </div>

          {/* Provider */}
          <div>
            <label
              htmlFor="provider"
              className="mb-2 block text-sm font-medium text-gray-700"
            >
              LLM Provider
            </label>

            <input
              id="provider"
              value="Gemini"
              disabled
              className="w-full rounded-lg border border-blue-200 bg-blue-50 px-4 py-3 text-sm text-gray-600"
            />
          </div>
        </div>

        <button
          onClick={handleStartEvaluation}
          disabled={starting || !selectedDataset}
          className="mt-6 rounded-lg bg-blue-600 px-6 py-3 text-sm font-semibold text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {starting ? "Running Evaluation..." : "Start Evaluation"}
        </button>
      </section>

      {/* Evaluation history */}
      <section className="rounded-xl border border-blue-100 bg-white p-6 shadow-sm">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-lg font-semibold text-gray-900">
              Evaluation History
            </h2>
            <p className="mt-1 text-sm text-gray-500">
              Previous evaluation runs and their results.
            </p>
          </div>

          <span className="rounded-lg bg-blue-50 px-3 py-1 text-sm font-medium text-blue-700">
            {runs.length} Runs
          </span>
        </div>

        {runs.length === 0 ? (
          <div className="mt-6 rounded-lg bg-blue-50 p-8 text-center">
            <p className="font-medium text-gray-700">
              No evaluation runs found.
            </p>
            <p className="mt-1 text-sm text-gray-500">
              Start your first evaluation to see results here.
            </p>
          </div>
        ) : (
          <div className="mt-6 overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead>
                <tr className="border-b border-blue-100 text-gray-500">
                  <th className="px-4 py-3 font-medium">Run ID</th>
                  <th className="px-4 py-3 font-medium">Dataset ID</th>
                  <th className="px-4 py-3 font-medium">Total Cases</th>
                  <th className="px-4 py-3 font-medium">Completed</th>
                  <th className="px-4 py-3 font-medium">Failed</th>
                  <th className="px-4 py-3 font-medium">Status</th>
                  <th className="px-4 py-3 font-medium">Action</th>
                </tr>
              </thead>

              <tbody>
                {runs.map((run) => (
                  <tr
                    key={run.id}
                    className="border-b border-gray-100 transition hover:bg-blue-50"
                  >
                    <td className="px-4 py-4 font-semibold text-gray-900">
                      #{run.id}
                    </td>

                    <td className="px-4 py-4 text-gray-600">
                      {run.dataset_id}
                    </td>

                    <td className="px-4 py-4 text-gray-600">
                      {run.total_cases}
                    </td>

                    <td className="px-4 py-4 font-medium text-green-600">
                      {run.completed_cases}
                    </td>

                    <td className="px-4 py-4 font-medium text-red-600">
                      {run.failed_cases}
                    </td>

                    <td className="px-4 py-4">
                      <span
                        className={`rounded-full px-3 py-1 text-xs font-medium ${
                          run.status === "completed"
                            ? "bg-green-50 text-green-700"
                            : run.status === "failed"
                              ? "bg-red-50 text-red-700"
                              : run.status === "running"
                                ? "bg-blue-50 text-blue-700"
                                : "bg-gray-100 text-gray-600"
                        }`}
                      >
                        {run.status}
                      </span>
                    </td>

                    <td className="px-4 py-4">
                      <Link
                        href={`/evaluations/${run.id}`}
                        className="font-medium text-blue-600 hover:text-blue-800"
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