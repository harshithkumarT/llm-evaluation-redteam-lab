
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  LayoutDashboard,
  Database,
  ClipboardCheck,
  ShieldCheck,
  BrainCircuit,
} from "lucide-react";

const navigation = [
  {
    name: "Dashboard",
    href: "/",
    icon: LayoutDashboard,
  },
  {
    name: "Datasets",
    href: "/datasets",
    icon: Database,
  },
  {
    name: "Evaluations",
    href: "/evaluations",
    icon: ClipboardCheck,
  },
  {
    name: "Red-Team Dashboard",
    href: "/redteam",
    icon: ShieldCheck,
  },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="sticky top-0 flex h-screen w-64 shrink-0 flex-col border-r border-blue-100 bg-white">
      {/* Logo */}
      <div className="border-b border-blue-100 px-6 py-6">
        <Link href="/" className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-blue-600 text-white shadow-md shadow-blue-200">
            <BrainCircuit size={25} />
          </div>

          <div>
            <h1 className="text-lg font-bold tracking-tight text-blue-950">
              EvalLab
            </h1>
            <p className="text-xs font-medium text-slate-400">
              LLM Evaluation Platform
            </p>
          </div>
        </Link>
      </div>

      {/* Navigation */}
      <nav className="flex-1 space-y-2 px-4 py-6">
        <p className="mb-4 px-3 text-xs font-bold uppercase tracking-wider text-slate-400">
          Main Menu
        </p>

        {navigation.map((item) => {
          const Icon = item.icon;

          const isActive =
            item.href === "/"
              ? pathname === "/"
              : pathname.startsWith(item.href);

          return (
            <Link
              key={item.name}
              href={item.href}
              className={`flex items-center gap-3 rounded-xl px-4 py-3 text-sm font-medium transition-all duration-200 ${
                isActive
                  ? "bg-blue-600 text-white shadow-md shadow-blue-200"
                  : "text-slate-600 hover:bg-blue-50 hover:text-blue-700"
              }`}
            >
              <Icon size={20} strokeWidth={2} />

              <span>{item.name}</span>

              {isActive && (
                <span className="ml-auto h-2 w-2 rounded-full bg-white" />
              )}
            </Link>
          );
        })}
      </nav>

      {/* Footer */}
      <div className="border-t border-blue-100 p-5">
        <div className="rounded-xl bg-blue-50 p-4">
          <p className="text-sm font-semibold text-blue-950">
            EvalLab
          </p>

          <p className="mt-1 text-xs text-slate-500">
            LLM Evaluation & Red-Team Lab
          </p>

          <div className="mt-3 flex items-center justify-between">
            <span className="text-xs font-medium text-blue-600">
              Version 0.1.0
            </span>

            <span className="h-2 w-2 rounded-full bg-green-500" />
          </div>
        </div>
      </div>
    </aside>
  );
}
