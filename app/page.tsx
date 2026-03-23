"use client";

import { useState } from "react";
import { REPOS, getDecisionsByRepo, type Decision } from "@/lib/seed-data";

const CONSTRAINT_CLASS_COLORS: Record<string, string> = {
  "State Validity / Lifecycle Integrity": "bg-blue-900/40 text-blue-300 border-blue-800",
  "Tooling ↔ Runtime Invariants": "bg-purple-900/40 text-purple-300 border-purple-800",
  "Coordinate System Integrity": "bg-teal-900/40 text-teal-300 border-teal-800",
  "Networking / Lockstep Simulation": "bg-orange-900/40 text-orange-300 border-orange-800",
  "Determinism / Replay Safety": "bg-yellow-900/40 text-yellow-300 border-yellow-800",
  "Mod / Content Compatibility": "bg-green-900/40 text-green-300 border-green-800",
  "Serialization / Schema Limits": "bg-rose-900/40 text-rose-300 border-rose-800",
};

function constraintClassColor(cls: string): string {
  return CONSTRAINT_CLASS_COLORS[cls] ?? "bg-zinc-800/40 text-zinc-300 border-zinc-700";
}

function TypeBadge({ type }: { type: Decision["type"] }) {
  if (type === "anti-decision") {
    return (
      <span className="inline-flex items-center gap-1 rounded px-2 py-0.5 text-xs font-medium bg-red-900/40 text-red-300 border border-red-800">
        <span>✕</span> Anti-Decision
      </span>
    );
  }
  return (
    <span className="inline-flex items-center gap-1 rounded px-2 py-0.5 text-xs font-medium bg-emerald-900/40 text-emerald-300 border border-emerald-800">
      <span>✓</span> Decision
    </span>
  );
}

function DecisionCard({ decision }: { decision: Decision }) {
  const [expanded, setExpanded] = useState(false);
  const prUrl = `https://github.com/${decision.repo_id}/pull/${decision.source_number}`;

  return (
    <div className="relative pl-8">
      {/* Timeline dot */}
      <div
        className={`absolute left-0 top-4 w-3 h-3 rounded-full border-2 ${
          decision.type === "anti-decision"
            ? "bg-red-600 border-red-400"
            : "bg-emerald-600 border-emerald-400"
        }`}
      />

      <div className="border border-zinc-800 rounded-lg bg-zinc-900/50 p-4 hover:border-zinc-700 transition-colors">
        <div className="flex flex-wrap items-start gap-2 mb-2">
          <span className="text-xs text-zinc-500 font-mono tabular-nums shrink-0 pt-0.5">
            {decision.date}
          </span>
          <TypeBadge type={decision.type} />
          <span
            className={`inline-block rounded px-2 py-0.5 text-xs font-medium border ${constraintClassColor(
              decision.constraint_class
            )}`}
          >
            {decision.constraint_class}
          </span>
          <span className="inline-block rounded px-2 py-0.5 text-xs font-medium bg-zinc-800 text-zinc-400 border border-zinc-700">
            {decision.subsystem}
          </span>
        </div>

        <h3 className="text-sm font-medium text-zinc-100 mb-1 leading-snug">
          {decision.title}
        </h3>

        <p className="text-xs text-zinc-400 mb-2">
          Constraint:{" "}
          <span className="text-zinc-300 font-medium">{decision.constraint_phrase}</span>
          {" · "}by{" "}
          <span className="text-zinc-300 font-mono">@{decision.authority}</span>
        </p>

        <blockquote className="border-l-2 border-zinc-700 pl-3 text-xs text-zinc-400 italic mb-3">
          &ldquo;{decision.quote}&rdquo;
        </blockquote>

        {expanded && (
          <div className="mt-2 mb-3 rounded bg-zinc-800/50 border border-zinc-700 p-3 text-xs text-zinc-400">
            <span className="text-zinc-500 font-medium uppercase tracking-wider text-[10px]">
              Why it can&apos;t be reversed
            </span>
            <p className="mt-1 leading-relaxed">{decision.constraint_test}</p>
          </div>
        )}

        <div className="flex items-center gap-3 mt-1">
          <button
            onClick={() => setExpanded(!expanded)}
            className="text-xs text-zinc-500 hover:text-zinc-300 transition-colors"
          >
            {expanded ? "Hide constraint" : "Why it's irreversible →"}
          </button>
          <a
            href={prUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="text-xs text-zinc-500 hover:text-zinc-300 transition-colors font-mono"
          >
            PR #{decision.source_number} ↗
          </a>
        </div>
      </div>
    </div>
  );
}

function RepoStats({ repoId }: { repoId: string }) {
  const decisions = getDecisionsByRepo(repoId);
  const antiCount = decisions.filter((d) => d.type === "anti-decision").length;
  const decCount = decisions.filter((d) => d.type === "decision").length;
  const classes = Array.from(new Set(decisions.map((d) => d.constraint_class)));

  return (
    <div className="flex flex-wrap gap-4 text-xs text-zinc-500 mb-6">
      <span>
        <span className="text-zinc-200 font-medium">{decisions.length}</span> total constraints
      </span>
      <span>
        <span className="text-emerald-400 font-medium">{decCount}</span> decisions
      </span>
      <span>
        <span className="text-red-400 font-medium">{antiCount}</span> anti-decisions
      </span>
      <span>
        <span className="text-zinc-200 font-medium">{classes.length}</span> constraint classes
      </span>
    </div>
  );
}

export default function HomePage() {
  const [activeRepo, setActiveRepo] = useState(REPOS[0]);
  const decisions = getDecisionsByRepo(activeRepo);

  return (
    <main className="max-w-3xl mx-auto px-4 py-12">
      {/* Header */}
      <div className="mb-10">
        <div className="flex items-center gap-2 mb-3">
          <span className="text-xs font-mono px-2 py-0.5 rounded bg-zinc-800 text-zinc-400 border border-zinc-700">
            CLI + UI
          </span>
          <span className="text-xs font-mono px-2 py-0.5 rounded bg-zinc-800 text-zinc-400 border border-zinc-700">
            Decision Archaeology
          </span>
        </div>
        <h1 className="text-3xl font-bold text-zinc-50 mb-2 tracking-tight">dArch</h1>
        <p className="text-zinc-400 text-base leading-relaxed max-w-xl">
          Reconstructs architectural decision timelines from public GitHub history.
          Surfaces what was decided, what was explicitly rejected, and why — from PR
          discussions and reverts.
        </p>
      </div>

      {/* Repo tabs */}
      <div className="mb-6">
        <p className="text-xs text-zinc-600 uppercase tracking-wider mb-3">
          Demo data — 5 open-source repos
        </p>
        <div className="flex flex-wrap gap-2">
          {REPOS.map((repo) => (
            <button
              key={repo}
              onClick={() => setActiveRepo(repo)}
              className={`px-3 py-1.5 rounded text-xs font-mono transition-colors ${
                activeRepo === repo
                  ? "bg-zinc-100 text-zinc-900 font-medium"
                  : "bg-zinc-800 text-zinc-400 hover:bg-zinc-700 hover:text-zinc-200 border border-zinc-700"
              }`}
            >
              {repo}
            </button>
          ))}
        </div>
      </div>

      {/* Stats */}
      <RepoStats repoId={activeRepo} />

      {/* Timeline */}
      <div className="relative">
        {/* Vertical line */}
        <div className="absolute left-[5px] top-4 bottom-4 w-px bg-zinc-800" />

        <div className="space-y-4">
          {decisions.map((decision) => (
            <DecisionCard key={decision.id} decision={decision} />
          ))}
        </div>
      </div>

      {/* Analyze CTA */}
      <div className="mt-12 border border-zinc-800 rounded-lg p-6 bg-zinc-900/30">
        <h2 className="text-sm font-semibold text-zinc-200 mb-1">
          Analyze your own repository
        </h2>
        <p className="text-xs text-zinc-500 mb-4 leading-relaxed">
          Run the dArch CLI locally or deploy the Python backend to analyze any public
          GitHub repo. Requires a GitHub token and OpenAI API key.
        </p>
        <div className="flex gap-2">
          <div className="flex-1 rounded border border-zinc-700 bg-zinc-800/50 px-3 py-2 text-xs text-zinc-500 font-mono">
            darch fetch owner/repo &amp;&amp; darch extract owner/repo &amp;&amp; darch timeline owner/repo
          </div>
        </div>
        <div className="flex gap-3 mt-4">
          <a
            href="https://github.com/imaglide/dArch"
            target="_blank"
            rel="noopener noreferrer"
            className="text-xs text-zinc-400 hover:text-zinc-200 transition-colors border border-zinc-700 rounded px-3 py-1.5"
          >
            GitHub →
          </a>
          <a
            href="https://github.com/imaglide/dArch#installation"
            target="_blank"
            rel="noopener noreferrer"
            className="text-xs text-zinc-400 hover:text-zinc-200 transition-colors border border-zinc-700 rounded px-3 py-1.5"
          >
            Installation docs →
          </a>
        </div>
      </div>
    </main>
  );
}
