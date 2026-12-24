
import Link from "next/link";

export default function DashboardPage() {
  return (
    <div className="space-y-8">

      <header>
        <h1 className="text-3xl font-bold text-blue-900">
          Dashboard
        </h1>

        <p className="mt-2 text-gray-500">
          Manage your datasets and evaluate LLM performance.
        </p>
      </header>

      <section className="grid gap-5 md:grid-cols-2">

        <Link
          href="/datasets"
          className="rounded-xl border border-blue-100 bg-white p-6 shadow-sm transition hover:border-blue-300 hover:shadow-md"
        >
          <h2 className="text-lg font-semibold text-blue-800">
            Datasets
          </h2>

          <p className="mt-2 text-sm text-gray-500">
            Browse your datasets and test cases.
          </p>

          <p className="mt-5 text-sm font-semibold text-blue-600">
            View datasets →
          </p>
        </Link>

        <Link
          href="/evaluations"
          className="rounded-xl border border-blue-100 bg-white p-6 shadow-sm transition hover:border-blue-300 hover:shadow-md"
        >
          <h2 className="text-lg font-semibold text-blue-800">
            Evaluations
          </h2>

          <p className="mt-2 text-sm text-gray-500">
            Start and monitor evaluation runs.
          </p>

          <p className="mt-5 text-sm font-semibold text-blue-600">
            View evaluations →
          </p>
        </Link>

      </section>
    </div>
  );
}
