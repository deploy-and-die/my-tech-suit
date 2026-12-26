"use client";

import { useEffect, useState } from "react";

const workflows = [
  {
    id: "accountant",
    title: "AI Accountant",
    context: "Karbon Business · Production ownership",
    description: "I own four interconnected backend services and the Windows connector, from multi-format ingestion through accounting workflows and two-way Tally sync.",
    sample: "sample-statement.pdf",
    stages: [
      ["Extract", "FinBox ingestion", "Read bank statements from PDF, Excel, and images."],
      ["Normalize", "MDS API", "Shape records and optimize database access with SQL and Redis."],
      ["Process", "Workflow processing", "Orchestrate workflows with Temporal and queue asynchronous work with SQS."],
      ["Sync", "Tally integration", "Move records through the Windows connector with retries and idempotency."],
    ],
    result: [["128", "rows extracted"], ["124", "ready to sync"], ["4", "flagged for review"]],
    evidence: [["98%", "reported parsing accuracy"], ["1,000+", "Tally connector users"]],
  },
  {
    id: "thunderbolt",
    title: "Thunderbolt",
    context: "Personal project · 60–65% complete",
    description: "A Tally backup decoder in development. This walkthrough shows how a sample backup could become structured accounting data.",
    sample: "sample-tally-backup",
    stages: [
      ["Inspect", "Backup input", "Inspect the sample backup and identify its contents."],
      ["Decode", "Record extraction", "Read accounting records from the backup structure."],
      ["Structure", "Data mapping", "Organize extracted records into ledgers and vouchers."],
      ["Review", "Structured output", "Show record counts and flag items that need review."],
    ],
    result: [["18", "ledgers"], ["64", "vouchers"], ["3", "flagged for review"]],
  },
];

function WorkflowDemo({ workflow }) {
  const [step, setStep] = useState(-1);
  const { stages } = workflow;
  const running = step >= 0 && step < stages.length;
  const complete = step === stages.length;
  const progress = complete ? 100 : Math.max(0, step) / stages.length * 100;
  const status = complete ? "Sample output ready" : running ? `${stages[step][0]} in progress` : "Ready to run";

  useEffect(() => {
    if (!running) return;
    const timer = window.setTimeout(() => setStep(step + 1), 750);
    return () => window.clearTimeout(timer);
  }, [running, step]);

  function run() {
    setStep(window.matchMedia("(prefers-reduced-motion: reduce)").matches ? stages.length : 0);
  }

  return (
    <details className="workflow-card portfolio-disclosure" id={`${workflow.id}-title`}>
      <summary>{workflow.title} walkthrough</summary>
      <header className="workflow-header">
        <div>
          <p className="workflow-context">{workflow.context}</p>
          <p>{workflow.description}</p>
        </div>
        <button type="button" onClick={run} aria-disabled={running} disabled={running}>
          {running ? "Running sample…" : complete ? "Replay sample" : "Run sample"}
        </button>
      </header>
      <div className="workflow-console">
        <div className="workflow-status"><code>{workflow.sample}</code><span role="status">{status}</span></div>
        <progress aria-label={`${workflow.title} sample progress`} value={progress} max={100} />
        <ol className="workflow-stages">
          {stages.map(([action, title, detail], index) => (
            <li key={action} data-state={step > index ? "done" : step === index ? "active" : "pending"}>
              <span className="workflow-action">{action}<span aria-hidden="true">{step > index ? "✓" : step === index ? "●" : "○"}</span></span>
              <strong>{title}</strong>
              <p>{detail}</p>
            </li>
          ))}
        </ol>
        <div className="workflow-results" data-complete={complete}>
          <p>Illustrative output</p>
          <dl>{workflow.result.map(([value, label]) => <div key={label}><dt>{label}</dt><dd>{complete ? value : "—"}</dd></div>)}</dl>
        </div>
      </div>
      {workflow.evidence && (
        <dl className="workflow-evidence">
          {workflow.evidence.map(([value, label]) => <div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}
        </dl>
      )}
    </details>
  );
}

export function WorkflowShowcase() {
  useEffect(() => {
    function revealLinkedWalkthrough() {
      const workflow = workflows.find(({ id }) => window.location.hash === `#${id}-title`);
      if (!workflow) return;
      const panel = document.getElementById(`${workflow.id}-title`);
      if (panel && !panel.open) {
        panel.open = true;
        panel.scrollIntoView();
      }
    }

    revealLinkedWalkthrough();
    window.addEventListener("hashchange", revealLinkedWalkthrough);
    return () => window.removeEventListener("hashchange", revealLinkedWalkthrough);
  }, []);

  return (
    <section className="section workflow-section" id="demos" aria-labelledby="workflow-title">
      <div className="workflow-heading">
        <h2 id="workflow-title">Interactive walkthroughs</h2>
      </div>
      {workflows.map((workflow) => <WorkflowDemo key={workflow.id} workflow={workflow} />)}
    </section>
  );
}
