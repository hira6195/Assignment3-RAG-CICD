
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import letter
from reportlab.lib.enums import TA_CENTER
from xml.sax.saxutils import escape


# -------------------------------------------------
# DOCUMENT SETUP
# -------------------------------------------------

doc = SimpleDocTemplate(
    "report.pdf",
    pagesize=letter,
    rightMargin=42,
    leftMargin=42,
    topMargin=48,
    bottomMargin=42
)

NAVY = colors.HexColor("#17365D")
BLUE = colors.HexColor("#2874A6")
LIGHT_BLUE = colors.HexColor("#EAF2F8")
LIGHT_GREY = colors.HexColor("#F2F4F4")
DARK = colors.HexColor("#263238")
GREEN = colors.HexColor("#218838")


# -------------------------------------------------
# STYLES
# -------------------------------------------------

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="MainTitle",
    parent=styles["Title"],
    fontSize=19,
    leading=24,
    textColor=NAVY,
    alignment=TA_CENTER,
    spaceAfter=7
))

styles.add(ParagraphStyle(
    name="Subtitle",
    parent=styles["Normal"],
    fontSize=9,
    leading=13,
    alignment=TA_CENTER,
    textColor=BLUE,
    spaceAfter=14
))

styles.add(ParagraphStyle(
    name="Section",
    parent=styles["Heading2"],
    fontSize=12,
    leading=15,
    textColor=NAVY,
    spaceBefore=7,
    spaceAfter=5
))

styles.add(ParagraphStyle(
    name="Subsection",
    parent=styles["Heading3"],
    fontSize=9.5,
    leading=12,
    textColor=BLUE,
    spaceBefore=5,
    spaceAfter=3
))

styles.add(ParagraphStyle(
    name="BodySmall",
    parent=styles["Normal"],
    fontSize=8.2,
    leading=11,
    textColor=DARK,
    spaceAfter=4
))

styles.add(ParagraphStyle(
    name="BulletSmall",
    parent=styles["Normal"],
    fontSize=8,
    leading=10.5,
    leftIndent=12,
    firstLineIndent=-8,
    textColor=DARK,
    spaceAfter=2
))

styles.add(ParagraphStyle(
    name="TableCellCustom",
    parent=styles["Normal"],
    fontSize=7.5,
    leading=9.5,
    textColor=DARK
))

styles.add(ParagraphStyle(
    name="TableHeaderCustom",
    parent=styles["Normal"],
    fontSize=7.5,
    leading=9,
    textColor=colors.white
))


# -------------------------------------------------
# HELPER FUNCTIONS
# -------------------------------------------------

content = []


def add_paragraph(text, style="BodySmall"):
    content.append(
        Paragraph(escape(text), styles[style])
    )


def add_bullets(items):
    for item in items:
        content.append(
            Paragraph("- " + escape(item), styles["BulletSmall"])
        )


def add_section(title):
    content.append(
        Paragraph(escape(title), styles["Section"])
    )


def add_table(rows, widths):
    formatted = []

    for row_index, row in enumerate(rows):
        style = (
            styles["TableHeaderCustom"]
            if row_index == 0
            else styles["TableCellCustom"]
        )

        formatted.append([
            Paragraph(escape(str(cell)), style)
            for cell in row
        ])

    table = Table(
        formatted,
        colWidths=widths,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, LIGHT_BLUE]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#BFC9CA")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))

    content.append(table)
    content.append(Spacer(1, 6))


def page_header_footer(canvas, document):
    canvas.saveState()

    canvas.setStrokeColor(LIGHT_BLUE)
    canvas.line(
        42, 32,
        letter[0] - 42, 32
    )

    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.grey)

    canvas.drawString(
        42, 21,
        "Assignment 3 - RAG System and CI/CD"
    )

    canvas.drawRightString(
        letter[0] - 42, 21,
        "Page " + str(document.page)
    )

    canvas.restoreState()


# =================================================
# PAGE 1 - PROJECT OVERVIEW
# =================================================

content.append(Spacer(1, 8))

content.append(Paragraph(
    "RETRIEVAL AUGMENTED GENERATION (RAG) SYSTEM",
    styles["MainTitle"]
))

content.append(Paragraph(
    "Assignment 3 | Implementation, Testing, Security and CI/CD Report",
    styles["Subtitle"]
))

content.append(HRFlowable(
    width="100%",
    thickness=1,
    color=BLUE,
    spaceAfter=10
))

add_section("1. Project Overview")

add_paragraph(
    "This project implements a Python-based Retrieval-Augmented "
    "Generation (RAG) system. It retrieves relevant information "
    "from local documents and uses the retrieved context to generate "
    "answers to user questions."
)

add_paragraph(
    "The project was extended with Git and GitHub version control, "
    "automated testing, code quality analysis, Docker containerization, "
    "GitHub Actions CI/CD pipelines and rollback functionality."
)

add_section("2. System Implementation")

add_paragraph(
    "The RAG system was developed using Python. Its core functionality "
    "was implemented without using LangChain or LlamaIndex."
)

add_table([
    ["Component", "Implementation"],
    ["Document Loading", "Loads text documents from the local knowledge base."],
    ["Text Chunking", "Splits documents into overlapping text chunks."],
    ["Embeddings", "Generates text embeddings for document representation."],
    ["Similarity Search", "Uses cosine similarity to identify relevant chunks."],
    ["Retrieval", "Returns relevant information based on the user query."],
    ["Answer Generation", "Constructs prompts using retrieved context."],
    ["Abstention", "Returns I don't know when sufficient information is unavailable."]
], [1.35 * inch, 5.15 * inch])

add_section("3. Main Project Features")

add_bullets([
    "Local document loading and preprocessing.",
    "Text chunking with configurable chunk size and overlap.",
    "Embedding generation and cosine similarity.",
    "Context-based information retrieval.",
    "Prompt construction and answer generation.",
    "Offline automated testing.",
    "Evaluation using answerable and unanswerable questions."
])

content.append(PageBreak())


# =================================================
# PAGE 2 - TESTING AND GIT WORKFLOW
# =================================================

add_section("4. Automated Testing")

add_paragraph(
    "Pytest was used to test normal cases, edge cases, invalid inputs, "
    "document retrieval, prompt construction and answer generation."
)

add_table([
    ["Testing Metric", "Result"],
    ["Total Automated Tests", "35"],
    ["Passed Tests", "35"],
    ["Failed Tests", "0"],
    ["Total Statements", "65"],
    ["Missed Statements", "0"],
    ["Overall Code Coverage", "100%"],
    ["Required CI Coverage", "70%"]
], [2.7 * inch, 3.8 * inch])

add_paragraph(
    "All 35 automated tests passed locally. The project achieved "
    "100% code coverage, exceeding the required 70% threshold."
)

add_section("5. Mutation Testing")

add_paragraph(
    "Mutation testing was performed using mutmut to evaluate the "
    "effectiveness of the automated test suite."
)

add_table([
    ["Mutation Metric", "Result"],
    ["Total Mutations", "197"],
    ["Mutations Killed", "195"],
    ["Mutations Survived", "2"],
    ["Mutation Score", "98.98%"]
], [2.7 * inch, 3.8 * inch])

add_paragraph(
    "The two surviving mutations were reviewed and recorded in the "
    "project report as equivalent mutations for the current implementation."
)

add_section("6. RAG Evaluation")

add_paragraph(
    "The evaluation dataset contained 15 questions: 12 answerable "
    "and 3 unanswerable. Two chunk configurations were compared."
)

add_table([
    ["Metric", "300 / 50", "500 / 100"],
    ["Total Chunks", "31", "20"],
    ["Hit Rate@3", "100%", "100%"],
    ["Answerable Hits", "12/12", "12/12"],
    ["Unanswerable Abstentions", "3/3", "3/3"],
    ["Abstention Rate", "100%", "100%"]
], [2.55 * inch, 1.95 * inch, 2.0 * inch])

add_paragraph(
    "Both configurations achieved the same measured retrieval and "
    "abstention results. The 500 / 100 configuration was selected "
    "because it produced fewer chunks while maintaining the same results."
)

add_section("7. Git and GitHub Workflow Practice")

add_table([
    ["Pull Requests", "Activities"],
    ["#2, #4, #6", "CI badge, README improvements and project structure documentation."],
    ["#7 and #8", "Merge conflict practice using separate branches."],
    ["#9", "Revert practice and restoration of earlier changes."],
    ["#10", "Intentional CI failure demonstration and correction."],
    ["#11", "AI-assisted workflow security review."],
    ["#12", "Docker containerization and automated CD pipeline."],
    ["#13", "Manual Docker rollback workflow."]
], [1.4 * inch, 5.1 * inch])

content.append(PageBreak())


# =================================================
# PAGE 3 - SECURITY AND CI
# =================================================

add_section("8. AI-Assisted Workflow Security Review")

add_paragraph(
    "An AI-assisted review was documented in workflow_review.md. "
    "The review identified seven security concerns in the supplied "
    "GitHub Actions workflow."
)

add_table([
    ["Security Issue", "Recommended Improvement"],
    ["Use of pull_request_target", "Use pull_request for normal untrusted PR testing."],
    ["Excessive write-all permissions", "Apply least-privilege permissions."],
    ["Unsafe PR checkout", "Avoid unsafe checkout in privileged workflows."],
    ["Secret exposure", "Never print API keys or secrets in logs."],
    ["Floating third-party actions", "Pin trusted actions to verified full commit SHAs."],
    ["Ignoring test failures", "Remove pytest || true."],
    ["Shell injection risk", "Pass untrusted input through environment variables."]
], [2.35 * inch, 4.15 * inch])

add_section("9. Continuous Integration (CI)")

add_paragraph(
    "GitHub Actions automates code quality checks and testing. "
    "The CI workflow runs on pushes to main and pull requests targeting main."
)

add_bullets([
    "Uses GitHub-hosted ubuntu-latest runners.",
    "Tests the project with Python 3.11 and Python 3.12.",
    "Runs Ruff for code quality checks.",
    "Runs pytest with coverage reporting.",
    "Enforces a minimum coverage requirement of 70%.",
    "Uses limited repository permissions."
])

add_section("10. SonarCloud Code Quality and Security")

add_paragraph(
    "SonarCloud was integrated to review code quality and security "
    "issues during pull requests. Security findings were addressed "
    "through full commit SHA pinning, locked dependencies with hashes, "
    "binary-only package installation and Docker non-root configuration."
)

add_paragraph(
    "The Docker workflow was also updated to ensure that the non-root "
    "container user cannot modify the copied application resources."
)

add_paragraph(
    "After the fixes, SonarCloud Quality Gate and CI checks passed "
    "for the Docker/CD pull request #12 and rollback pull request #13."
)

content.append(PageBreak())


# =================================================
# PAGE 4 - DOCKER, CD AND ROLLBACK
# =================================================

add_section("11. Docker Containerization")

add_paragraph(
    "A Dockerfile was created using the Python 3.11 slim base image "
    "to package the RAG application and its smoke test."
)

add_bullets([
    "Creates a dedicated non-root app user.",
    "Copies application files without transferring ownership to the app user.",
    "Runs the container using USER app.",
    "Keeps copied application resources owned by root.",
    "Executes smoke_test.py when the container starts."
])

add_paragraph(
    "The local Docker image build completed successfully. The container "
    "smoke test confirmed document loading, chunking and retrieval."
)

add_section("12. Continuous Delivery (CD)")

add_paragraph(
    "The CD workflow automates testing, Docker image creation, "
    "publishing to GitHub Container Registry (GHCR), staging validation "
    "and a protected production workflow."
)

add_table([
    ["Stage", "Activity"],
    ["1. Run Tests", "Ruff, pytest and coverage checks."],
    ["2. Build and Publish", "Builds Docker image and publishes commit SHA and latest tags to GHCR."],
    ["3. Staging", "Pulls the image and runs the container smoke test."],
    ["4. Production", "Uses a protected production environment with manual approval."]
], [1.45 * inch, 5.05 * inch])

add_paragraph(
    "GitHub Environments named staging and production were configured. "
    "The production environment requires manual reviewer approval."
)

add_paragraph(
    "The CD pipeline completed successfully. Docker images were "
    "published to GHCR and the staging and production workflow jobs "
    "completed successfully."
)

add_section("13. Manual Docker Rollback")

add_paragraph(
    "A separate rollback.yml workflow was created using workflow_dispatch. "
    "It accepts an earlier image's full 40-character commit SHA, validates "
    "the value, authenticates with GHCR and pulls the selected Docker image."
)

add_bullets([
    "Uses the protected production environment.",
    "Requires production approval before the rollback job proceeds.",
    "Validates the supplied image tag.",
    "Pulls the earlier image from GHCR.",
    "Runs the image and checks its smoke test."
])

add_paragraph(
    "Rollback Pipeline run #2 completed successfully in approximately "
    "10 seconds. The image tagged with commit "
    "179f5fd3d3e585afe507d4a5ac81e715b682b82d was pulled successfully."
)

add_paragraph(
    "The rollback log confirmed: Smoke test passed: RAG document loading, "
    "chunking and retrieval. It also displayed the message "
    "'Rollback successful. Earlier image deployed.'"
)

add_section("14. Scope and Conclusion")

add_paragraph(
    "The CD and rollback workflows execute Docker containers on "
    "GitHub-hosted runners. These runs demonstrate image publishing, "
    "staging validation, production approval and rollback execution. "
    "They do not establish a permanently running external production server."
)

add_paragraph(
    "The assignment demonstrates RAG implementation, automated testing, "
    "GitHub collaboration, secure workflow practices, Docker containerization, "
    "CI/CD automation and manual rollback verification. The project achieved "
    "100% code coverage, a recorded 98.98% mutation score and successful "
    "CI/CD and rollback workflow runs."
)


# -------------------------------------------------
# BUILD PDF
# -------------------------------------------------

doc.title = "Assignment 3 - RAG System and CI/CD Report"
doc.author = "Assignment 3 Project"

doc.build(
    content,
    onFirstPage=page_header_footer,
    onLaterPages=page_header_footer
)

print("report.pdf created successfully!")
