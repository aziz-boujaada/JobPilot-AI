
# JobPilot AI

> AI-powered job application automation with personalized resumes, human approval, and application tracking.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![n8n](https://img.shields.io/badge/n8n-3.4.1-EA4B71)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED)
![Python](https://img.shields.io/badge/Python-3.12-3776AB)
![License](https://img.shields.io/badge/license-MIT-green)

## Overview

JobPilot AI is an open-source, self-hosted automation
workflow designed to simplify the job application process.

It analyzes job descriptions, evaluates candidate
compatibility, generates personalized LaTeX resumes,
writes professional application emails, and tracks
applications through Google Sheets.

Every application requires explicit human approval
before being sent.

## Features

- AI-powered job description analysis
- Candidate compatibility scoring
- Matching and missing skills detection
- Dynamic candidate configuration
- Personalized LaTeX resume generation
- Automatic PDF compilation
- Configurable profile photo
- Dynamic PDF filenames
- Personalized application emails
- Human approval before sending
- Recruiter email validation
- Gmail integration
- Google Sheets application tracking
- Configurable follow-up dates
- Chat-based interaction
- Self-hosted Docker infrastructure

## Architecture

```mermaid
flowchart TD
    A[Chat Trigger] --> B[Candidate Configuration]
    B --> C[AI Agent]
    D[Groq Chat Model] -.-> C
    E[Structured Output Parser] -.-> C
    C --> F[Generate CV]
    F --> G[LaTeX Compiler]
    G --> H[Human Approval]
    H --> I{Approved and Valid Email?}
    I -->|Yes| J[Restore PDF]
    J --> K[Gmail]
    K --> L[Google Sheets]
    L --> M[Success Message]
    I -->|No| N[Cancellation Message]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow automation |
| Groq | AI inference |
| JavaScript | Data processing and CV generation |
| Python | PDF compilation service |
| Flask | REST API |
| Gunicorn | WSGI server |
| LaTeX | Resume typesetting |
| Docker | Containerization |
| Gmail API | Email delivery |
| Google Sheets API | Application tracking |

## Project Structure

```text
JobPilot-AI/
├── assets/
│   └── .gitkeep
├── config/
│   └── candidate.example.json
├── docs/
├── latex-compiler/
│   ├── app.py
│   └── Dockerfile
├── output/
│   └── .gitkeep
├── workflows/
│   └── jobpilot-ai.json
├── .env.example
├── .gitignore
├── docker-compose.yml
├── LICENSE
└── README.md
```

## Prerequisites

Before installing JobPilot AI, make sure you have:

- Docker
- Docker Compose
- A Groq API account
- A Google account
- Gmail OAuth2 credentials
- Google Sheets OAuth2 credentials

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/aziz-boujaada/JobPilot-AI.git
cd JobPilot-AI
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Update the environment variables according to your needs.

### 3. Start the infrastructure

```bash
docker compose up -d --build
```

Verify the containers:

```bash
docker compose ps
```

### 4. Access n8n

Open your browser:

http://localhost:5678

Create your local n8n account if required.

### 5. Import the workflow

1. Open n8n.
2. Create a new workflow.
3. Select Import from File.
4. Import workflows/jobpilot-ai.json.
5. Save the workflow.

## Candidate Configuration

The candidate profile is centralized in the
Candidate Configuration node.

Use the provided example:

config/candidate.example.json

Replace the JSON content of the Candidate Configuration
node with your own profile.

The example file is a reference template. The workflow
does not automatically load it from the filesystem.

The configuration supports:

- Personal information
- Professional summary
- Technical skills
- Professional experiences
- Academic and personal projects
- Education
- Certifications
- Languages
- Candidate preferences

No JavaScript or LaTeX modifications are required
to change the candidate profile.

### Optional Profile Photo

Place your profile photo at:

```text
assets/me.png
```

Enable the photo in Candidate Configuration:

```json
{
  "include_photo": true
}
```

Set this preference to false to generate a resume
without a photo.

Personal photos are excluded from Git tracking.

## Credentials Configuration

### Groq

1. Create an account at https://console.groq.com.
2. Generate an API key.
3. Create a Groq credential in n8n.
4. Select the credential in the Groq Chat Model node.
5. Select a compatible model supporting tool calling.



## Google Integration Setup

Google OAuth2 configuration is required to enable
Gmail delivery and Google Sheets tracking.

A complete step-by-step guide is available:

[Google OAuth2 Setup Guide](docs/GOOGLE_OAUTH_SETUP.md)

The guide covers:

- Google Cloud project creation
- Gmail, Google Sheets and Google Drive APIs
- OAuth consent screen
- Test users
- Client ID and Client Secret
- OAuth redirect URI
- Gmail configuration
- Google Sheets configuration
- End-to-end testing
- Common authentication errors
- Security best practices

### Gmail

1. Create a Google Cloud project.
2. Enable the Gmail API.
3. Configure the OAuth consent screen.
4. Create OAuth2 client credentials.
5. Use the OAuth redirect URL provided by n8n.
6. Connect your Gmail account in n8n.
7. Select your credential in the Gmail node.

### Google Sheets

1. Enable the Google Sheets API and Google Drive API.
2. Configure the required OAuth2 credentials.
3. Connect your Google account in n8n.
4. Create a spreadsheet named JobPilot Tracking.
5. Create a sheet named Candidatures.
6. Select your spreadsheet in the Google Sheets node.

Create the following column headers:

| Column |
|---|
| Entreprise |
| Poste |
| Email |
| Matching |
| Date envoi |
| Statut |
| Message ID |
| Thread ID |
| Date relance |

## Usage

1. Open the workflow chat interface.
2. Paste a job description.
3. JobPilot AI analyzes the requirements.
4. The AI evaluates candidate compatibility.
5. A personalized LaTeX resume is generated.
6. The compilation service produces a PDF.
7. The application details and email are displayed.
8. Approve or reject the application.
9. If approved and the email passes validation,
   the application is sent through Gmail.
10. The application is recorded in Google Sheets.

Always review the generated content before approving
a real job application.

## Example Job Description

```text
EXAMPLE TECH is hiring a Junior Full Stack Developer.

Required skills:
- JavaScript
- TypeScript
- React
- Node.js
- PostgreSQL
- Docker
- Git

Experience: Junior

Location: Remote

Send your application to:
recruitment@example.com

Email subject: Junior Full Stack Developer
```

This is a fictional example. The reserved example.com
address will be blocked by email validation.

For an end-to-end email test, replace it with an
email address you control.

## Human Approval

JobPilot AI requires explicit human confirmation
before sending an application.

An application can only proceed when:

- The user approves the application.
- The recruiter email passes validation.
- The generated PDF is available.

Rejected or invalid applications are not sent.

## Security and Privacy

- Local n8n access by default
- Private Docker network
- LaTeX shell escape disabled
- Non-root compilation container
- Read-only compiler filesystem
- CPU, memory and process limits
- Compilation timeout
- Sanitized PDF filenames
- Reserved email domain filtering
- Human approval before email delivery
- Credentials configured locally in n8n

Personal configuration, photos, generated documents,
and credentials should never be committed to Git.

Job descriptions and candidate information are sent
to the configured AI provider for processing.

Self-hosting the workflow does not mean that
AI processing is entirely local.

This project is intended for local, trusted use.
The compiler should not be publicly exposed.

## Troubleshooting

### Check container status

```bash
docker compose ps
```

### Check n8n logs

```bash
docker logs jobpilot_n8n --tail 50
```

### Check compiler logs

```bash
docker logs jobpilot_latex --tail 50
```

### Restart services

```bash
docker compose restart
```

### Rebuild the compiler

```bash
docker compose up -d --build latex-compiler
```

If the AI returns invalid JSON, check the model,
token limit, and Structured Output Parser configuration.

Never remove the n8n volume unless you intend to
delete your local workflows and credentials.

## Current Limitations

- Duplicate applications are not automatically detected.
- Direct PDF preview inside the chat is not supported.
- The default LaTeX resume layout uses French headings.
- AI matching scores are estimates, not hiring probabilities.
- AI-generated content may contain inaccuracies.
- Large candidate profiles may produce multi-page resumes.
- API availability and usage limits depend on providers.

## Roadmap

- [ ] Duplicate application detection
- [ ] PDF preview before approval
- [ ] Multiple resume templates
- [ ] Multilingual resume generation
- [ ] Automatic follow-up reminders
- [ ] Application analytics dashboard
- [ ] Web-based candidate profile editor
- [ ] Support for additional AI providers
- [ ] Application history and status management

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a pull request.

Please report bugs and propose improvements
through GitHub Issues.

## License

JobPilot AI is released under the MIT License.

See the [LICENSE](LICENSE) file for more details.

Copyright (c) 2026 Aziz Boujaada.

## Author

**Aziz Boujaada**

- GitHub: https://github.com/aziz-boujaada
- LinkedIn: https://www.linkedin.com/in/aziz-boujaada/

---

Built with n8n, Docker, LaTeX and AI.
If you find this project useful, consider giving
the repository a star.
