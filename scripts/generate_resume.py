from argparse import ArgumentParser
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "Syed_Zaid_Ali_Resume.pdf"

NAVY = colors.HexColor("#07172B")
BLUE = colors.HexColor("#176EDB")
SLATE = colors.HexColor("#526174")
LIGHT = colors.HexColor("#D8E2F0")


def section(title, styles, space_before=5):
    return [
        Spacer(1, space_before),
        Paragraph(title.upper(), styles["section"]),
        HRFlowable(width="100%", thickness=0.7, color=LIGHT, spaceBefore=2, spaceAfter=5.5),
    ]


def role_header(role, company, dates, styles):
    return Paragraph(
        f"<b>{role}</b>  |  {company}  |  <font color='#526174'>{dates}</font>",
        styles["role"],
    )


def bullet(text, styles):
    return Paragraph(f"- {text}", styles["bullet"])


def build_resume(commenda=False):
    output = OUTPUT.with_name("Syed_Zaid_Ali_Resume_Commenda.pdf") if commenda else OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(output),
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=10 * mm,
        bottomMargin=7 * mm,
        title="Syed Zaid Ali - Backend Engineer Resume",
        author="Syed Zaid Ali",
        subject="Software Engineer with 4.5 years in backend systems, FinTech, and AI accounting",
    )

    base = getSampleStyleSheet()
    styles = {
        "name": ParagraphStyle(
            "Name",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=29,
            leading=31,
            textColor=NAVY,
            alignment=TA_CENTER,
            spaceAfter=3,
        ),
        "headline": ParagraphStyle(
            "Headline",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10.5,
            leading=12.5,
            textColor=BLUE,
            alignment=TA_CENTER,
            spaceAfter=4,
        ),
        "contact": ParagraphStyle(
            "Contact",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8.5,
            leading=10.5,
            textColor=SLATE,
            alignment=TA_CENTER,
            spaceAfter=1,
        ),
        "profiles": ParagraphStyle(
            "Profiles",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8.5,
            leading=10.5,
            textColor=BLUE,
            alignment=TA_CENTER,
            spaceAfter=0,
        ),
        "section": ParagraphStyle(
            "Section",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=8.6,
            leading=10,
            textColor=BLUE,
            spaceAfter=0,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8.7,
            leading=11,
            textColor=NAVY,
            alignment=TA_LEFT,
            spaceAfter=1,
        ),
        "role": ParagraphStyle(
            "Role",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=9.2,
            leading=11,
            textColor=NAVY,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8.25,
            leading=10.2,
            textColor=NAVY,
            leftIndent=7,
            firstLineIndent=-7,
            spaceAfter=1,
        ),
        "skills": ParagraphStyle(
            "Skills",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8.1,
            leading=10,
            textColor=NAVY,
        ),
    }

    story = [
        Paragraph("Syed Zaid Ali", styles["name"]),
        Paragraph(
            "SOFTWARE ENGINEER  |  BACKEND &amp; PLATFORM SYSTEMS" if commenda
            else "SOFTWARE ENGINEER  |  BACKEND SYSTEMS  |  FINTECH &amp; AI",
            styles["headline"],
        ),
        Paragraph(
            "+91 9900713753  |  "
            '<a href="mailto:zaidali753@gmail.com" color="#176EDB">zaidali753@gmail.com</a>  |  '
            "Bengaluru, India",
            styles["contact"],
        ),
        Paragraph(
            '<a href="https://www.linkedin.com/in/zaid-ali-b409501a4/" color="#176EDB">LinkedIn</a>  |  '
            '<a href="https://github.com/compile-and-cry" color="#176EDB">GitHub</a>  |  '
            '<a href="https://medium.com/@zaidali753" color="#176EDB">Medium</a>',
            styles["profiles"],
        ),
    ]

    story += section("Professional Summary", styles, space_before=0)
    story.append(
        Paragraph(
            "Backend software engineer with 4.5 years in fintech and AI accounting. Own four interconnected services and a Windows connector, from architecture and release through production support. Built document ingestion, accounting integrations, and payment reconciliation services that process millions of transactions daily."
            if commenda else
            "Backend engineer with 4.5 years in fintech and AI accounting. Own the AI Accountant workflow end to end, from system design and feature delivery through release and production support. Previously owned payment reconciliation services processing millions of transactions daily.",
            styles["body"],
        )
    )

    story += section("Experience", styles)
    story.append(role_header("Software Development Engineer II (SDE II)", "Karbon Business / AI Accountant", "Oct 2024 - Present", styles))
    karbon_bullets = [
        "Own AI Accountant end to end across <b>four interconnected backend services</b> and the Windows connector app. Lead the MDS API rewrite, define service boundaries, and troubleshoot failures across the workflow.",
        "Typically <b>ship one or two features every two weeks</b> while managing concurrent workstreams, including releases for critical synchronization workflows.",
        "Use <b>Temporal</b> to orchestrate workflows and <b>Amazon SQS</b> for asynchronous processing. Improve backend performance with <b>Redis caching</b> and SQL query optimization.",
        "Train and mentor a junior engineer on the end-to-end application flow and backend development while coordinating delivery across features.",
        "Reduced bank-statement processing effort 70%, achieved 98% parsing accuracy, and improved onboarding 40% by building FinBox ingestion for PDF, Excel, and image inputs.",
        "Drove 3x adoption across 1,000+ users by building real-time, bi-directional Tally APIs and a Windows connector with idempotency, retries, and reconciliation.",
        "Cut onboarding incident recovery time 95% and service failures 50% through root-cause analysis, better observability, and preventive fixes. Raised unit and integration test coverage to 80%.",
        "Delivered Multi-user Flow, Journal Voucher Flow, Billing Module, and single sign-on (SSO) with OAuth 2.0 using authorization controls and feature-flagged rollouts.",
        "Continue to support production prepaid-card workflows alongside AI Accountant ownership.",
        "<b>Recognition</b> - Received bonuses in two consecutive months, October and November 2026.",
        "<b>Upcoming contribution</b> - Support development of two-way and three-way reconciliation workflows that use policies and AI agents to automate transaction matching.",
    ]
    if commenda:
        karbon_bullets = [
            "Own the AI Accountant product workflow across four backend services and a Windows connector. Led the MDS API rewrite, established service boundaries, and moved business logic and query orchestration out of the HTTP layer.",
            "Orchestrate accounting workflows with Temporal and use Amazon SQS for asynchronous processing. Improve database access through SQL query optimization and Redis caching.",
            "Built FinBox ingestion for PDF, Excel, and image bank statements, reducing manual processing effort by 70%, achieving 98% parsing accuracy, and improving onboarding by 40%.",
            "Built bidirectional Tally synchronization with idempotency, retries, and reconciliation. The APIs and Windows connector drove 3x adoption across 1,000+ users.",
            "Traced an overly broad transaction sync to a missing transaction-type filter in a shared table and scoped the query to the intended records.",
            "Reduced onboarding incident recovery time by 95% and service failures by 50% through root-cause analysis, observability, and preventive fixes. Raised automated test coverage to 80%.",
            "Shipped multi-user accounting, journal vouchers, billing, and SSO with OAuth 2.0. Used authorization controls and feature flags to roll out changes safely.",
            "Typically ship one or two features every two weeks while mentoring a junior engineer and supporting prepaid-card workflows.",
            "<b>Recognition</b> - Awarded bonuses in two consecutive months (October and November 2026).",
        ]
    story.extend(bullet(item, styles) for item in karbon_bullets)

    story.append(Spacer(1, 1.5))
    story.append(role_header("Backend Engineer", "Juspay", "Sep 2022 - May 2024", styles))
    juspay_bullets = [
        "Sustained reconciliation of millions of payment transactions daily by owning the design, implementation, deployment, monitoring, and production support of distributed microservices.",
        "Improved maintainability and engineering efficiency 40% by refactoring service components, reviewing code, and standardizing reusable APIs, cron jobs, and ETL workflows.",
        "Reduced merchant integration latency 30% by redesigning API and data-access paths and coordinating delivery across product and engineering teams.",
        "Accelerated releases 50% while keeping production downtime below 1% by implementing CI/CD automation with Docker and Jenkins.",
    ]
    story.extend(bullet(item, styles) for item in juspay_bullets)

    story.append(Spacer(1, 1.5))
    story.append(role_header("Technical Product Analyst Intern", "Juspay", "Feb 2022 - Aug 2022", styles))
    intern_bullets = [
        "Improved production visibility by architecting a Kafka-based real-time logging pipeline and Kibana-style monitoring dashboard.",
        "Accelerated product iteration 25% and improved data-collection accuracy to 95% by translating customer feedback into measurable workflow changes.",
    ]
    story.extend(bullet(item, styles) for item in intern_bullets)

    story += section("Personal Projects", styles)
    story.append(
        Paragraph(
            "<b>Thunderbolt | Tally Backup Decoder</b> - Building a tool to decode Tally backup files and extract accounting data. In development, approximately 60-65% complete.",
            styles["body"],
        )
    )

    story += section("Technical Skills", styles)
    story.append(Paragraph("<b>Languages & APIs:</b> Python, Rust, Actix, Django, FastAPI, REST APIs  |  <b>Data:</b> PostgreSQL, SQL, Redis, BigQuery, ClickHouse, ETL", styles["skills"]))
    story.append(Paragraph("<b>Architecture & reliability:</b> Distributed systems, microservices, object-oriented design, design patterns, event-driven architecture, high availability, scalability, idempotency, retries, reconciliation", styles["skills"]))
    story.append(Paragraph("<b>Workflow orchestration & messaging:</b> Temporal, Amazon SQS, Kafka", styles["skills"]))
    story.append(Paragraph("<b>Delivery & engineering:</b> Docker, Jenkins, CI/CD, AWS, Azure, Git, GitHub, unit and integration testing, technical design documents, code and architecture reviews, mentoring, root-cause analysis", styles["skills"]))
    story.append(Paragraph("<b>AI developer tools:</b> Cursor, OpenAI Codex, Claude, prompt engineering, test generation, code review, technical documentation, rapid prototyping", styles["skills"]))

    story += section("Education", styles)
    story.append(Paragraph("<b>BE, Information Technology</b>  |  Chandigarh University, India  |  2019 - 2023", styles["body"]))

    doc.build(story)
    print(output)


if __name__ == "__main__":
    parser = ArgumentParser(description="Generate the résumé PDF.")
    parser.add_argument("--commenda", action="store_true", help="Generate the Commenda application version.")
    build_resume(commenda=parser.parse_args().commenda)
