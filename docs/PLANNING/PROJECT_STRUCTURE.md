# Project Structure

This document outlines the organization of the codebase and documentation to help contributors navigate the project effectively.

## 📁 Repository Overview

```text
.
├── app.py                      # Flask application entry point
├── cribl_api.py                # Cribl API client wrapper
├── graph_generator.py          # Core logic for generating Graphviz graphs
├── Dockerfile                  # Docker image definition
├── docker-compose.yml          # Docker Compose configuration
├── requirements.txt            # Python dependencies
├── .env.example                # Example environment variables
├── README.md                   # Main project overview and setup
├── DOCUMENTATION.md            # Master documentation index
├── CONTRIBUTING.md             # Guidelines for contributors
├── AGENTS.md                   # Documentation for AI agents
├── templates/                  # HTML templates
│   ├── index.html              # Main visualization page
│   └── error.html              # Error display page
├── tests/                      # Test suite
│   ├── test_cribl_api.py       # API client unit tests
│   └── test_graph_generator.py # Graph generation unit tests
└── docs/                       # Organized Documentation
    ├── ARCHITECTURE.md         # High-level architecture overview
    ├── PLANNING/               # Feature plans and roadmaps
    │   ├── PROJECT_STRUCTURE.md# This file
    │   ├── FEATURES.md         # List of planned features
    │   └── FEATURE_FEASIBILITY.md # Feasibility study for features
    ├── IMPLEMENTATION/         # Implementation reports
    │   └── DELIVERY_SUMMARY.md # Summary of delivered features
    ├── FEATURES/               # Specific feature documentation
    │   ├── FEATURE_1/          # Observability and Metrics Overlay
    │   └── FEATURE_2/          # Configuration Analysis and Validation
    └── API/                    # API and code references
        ├── CODE_REFERENCE.md   # Detailed Python API documentation
        └── cribl_api_*.md      # Local copies of Cribl API guides
```

## 📖 Navigating Documentation

Start at **[DOCUMENTATION.md](../../DOCUMENTATION.md)** to find links to all major areas of the documentation.

*   **To understand how it works**: Read `docs/ARCHITECTURE.md`.
*   **To see the code documentation**: Read `docs/API/CODE_REFERENCE.md`.
*   **To learn about specific features**: Check `docs/FEATURES/`.
