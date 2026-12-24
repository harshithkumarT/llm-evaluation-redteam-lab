"use client";

import { useEffect, useState } from "react";
import { getDatasets } from "../lib/api/datasets";
import { getDatasetTestCases } from "../lib/api/test-cases";
import type { Dataset } from "../types/dataset";

export default function DatasetsPage() {
  const [datasets, setDatasets] = useState<Dataset[]>([]);
  const [testCaseCounts, setTestCaseCounts] = useState<Record<number, number>>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadDatasets() {
      try {
        const data = await getDatasets();
        setDatasets(data);

        const counts = await Promise.all(
          data.map(async (dataset) => {
            const cases = await getDatasetTestCases(dataset.id);
            return [dataset.id, cases.length] as const;
          })
        );

        setTestCaseCounts(Object.fromEntries(counts));
      } catch (err) {
        setError(
          err instanceof Error ? err.message : "Failed to load datasets"
        );
      } finally {
        setLoading(false);
      }
    }

    loadDatasets();
  }, []);

  if (loading) return <p>Loading datasets...</p>;
  if (error) return <p className="text-red-600">{error}</p>;

  return (
    <div>
      <h1 className="text-2xl font-bold text-blue-700">Datasets</h1>
      <p className="mt-1 text-sm text-gray-500">
        Manage your evaluation datasets.
      </p>

      <div className="mt-6 grid gap-5 md:grid-cols-2 xl:grid-cols-3">
        {datasets.map((dataset) => (
          <div
            key={dataset.id}
            className="rounded-xl border border-blue-100 bg-white p-6 shadow-sm"
          >
            <h2 className="text-lg font-semibold text-gray-900">
              {dataset.name}
            </h2>

            <p className="mt-2 text-sm text-gray-500">
              {dataset.description ?? "No description available"}
            </p>

            <div className="mt-5 flex items-center justify-between border-t border-blue-50 pt-4">
              <span className="text-sm text-gray-500">Test cases</span>
              <span className="rounded-lg bg-blue-50 px-3 py-1 font-semibold text-blue-700">
                {testCaseCounts[dataset.id] ?? 0}
              </span>
            </div>

            <p className="mt-3 text-xs text-gray-400">
              Created: {new Date(dataset.created_at).toLocaleDateString()}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}