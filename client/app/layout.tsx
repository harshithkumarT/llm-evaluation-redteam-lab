import type { Metadata } from "next";
import { Suspense } from "react";

import Sidebar from "./components/layout/sidebar";
import "./globals.css";

export const metadata: Metadata = {
  title: "EvalLab | LLM Evaluation",
  description: "LLM Evaluation and Red-Team Platform",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body className="bg-blue-50 text-gray-900">
        <div className="flex min-h-screen">
          <Suspense
            fallback={
              <aside className="min-h-screen w-64 shrink-0 bg-white" />
            }
          >
            <Sidebar />
          </Suspense>

          <main className="min-w-0 flex-1 p-8">
            {children}
          </main>
        </div>
      </body>
    </html>
  );
}