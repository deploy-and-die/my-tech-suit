const projects = [
  {
    id: "ironwarden",
    title: "IRONWARDEN",
    area: "Release engineering",
    status: "Open source · In development",
    headline: "The Guardian of Production.",
    description: "I’m building an AI-powered platform for change intelligence, release management, and production recovery. The goal is to help engineering teams spot conflicting changes, avoid unnecessary deployment blockers, and respond to regressions.",
    categories: [
      ["Change intelligence", "Surface changes that could conflict before a release."],
      ["Release management", "Help teams deploy independently with clear release context."],
      ["Production recovery", "Help responders connect regressions to recent changes."],
    ],
    note: "Ship independently. Deploy confidently. Recover intelligently.",
    href: "https://github.com/compile-and-cry/IRONWARDEN",
  },
  {
    id: "hulkbuster",
    title: "Hulkbuster",
    area: "Identity infrastructure",
    status: "Rust prototype",
    headline: "Self-hosted identity for enterprises.",
    description: "I’m building a Rust-powered identity and access management platform for organizations that want control over where they run identity services, how they manage access, and how they verify privileged changes.",
    categories: [
      ["Passwordless access", "Passkeys and WebAuthn, with OpenID Connect for application sign-in."],
      ["Verifiable audit trails", "Independently check signed audit records."],
      ["Privileged approvals", "Require approval from multiple operators for sensitive changes."],
    ],
    note: "Roadmap: scalable multi-tenant deployments, plus AI-assisted threat detection, behavioral analytics, adaptive access policies, and agents that support security operations.",
    href: "https://github.com/compile-and-cry/Hulkbuster",
  },
];

export function FeaturedProjects() {
  return projects.map(({ id, title, area, status, headline, description, categories, note, href }) => (
    <article className="flagship" id={id} key={id} aria-labelledby={`${id}-title`}>
      <div className="flagship-story">
        <p className="flagship-category">{area}</p>
        <h3 id={`${id}-title`}>{title}</h3>
        <p className="flagship-headline">{headline}</p>
        <p>{description}</p>
        <a href={href}>View {title} on GitHub</a>
      </div>
      <details className="flagship-details portfolio-disclosure">
        <summary>{id === "ironwarden" ? "Platform vision" : "Capabilities and roadmap"}</summary>
        <p className="flagship-category">{status}</p>
        <dl>
          {categories.map(([label, detail]) => (
            <div key={label}><dt>{label}</dt><dd>{detail}</dd></div>
          ))}
        </dl>
        <p className="flagship-note">{note}</p>
      </details>
    </article>
  ));
}
