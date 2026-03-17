# Cribl Pipeline Visualizer Documentation Index

Welcome to the documentation for the **Cribl Pipeline Visualizer**. This document serves as the central hub for finding all relevant information about the project.

## 🚀 Getting Started

*   **[Project Overview & Setup](README.md)**: Start here for installation instructions, configuration details, and basic usage.
*   **[How to Contribute](CONTRIBUTING.md)**: Guidelines for setting up your development environment, running tests, and submitting pull requests.

## 🏗️ Architecture & Technical Reference

*   **[Architecture Overview](docs/ARCHITECTURE.md)**: A high-level look at the system design, components, and data flow.
*   **[Code Reference](docs/CODE_REFERENCE.md)**: Detailed technical documentation covering the API client (`cribl_api.py`), graph generation logic (`graph_generator.py`), application routing (`app.py`), and environment variables.

## 🎯 Feature Guides

The application includes several advanced features for visualizing your Cribl deployment.

### [Feature #1: Observability and Metrics Overlay](docs/FEATURES/FEATURE_1/README.md)
*   **Live Traffic Indicators**: Overlay EPS metrics on nodes and edges.
*   **Health Status**: Color-code nodes based on error and drop rates.
*   **Detailed Guide**: [Complete Feature #1 Documentation](docs/FEATURE_1_METRICS_OVERLAY.md)
*   **Quick Reference**: [5-Minute Guide](FEATURE_1_QUICK_REFERENCE.md)

### [Feature #2: Configuration Analysis and Validation](docs/FEATURES/FEATURE_2/README.md)
*   **Orphan Detection**: Visually flag unused inputs and outputs.
*   **Disabled Highlighting**: Show disabled components in a faded state.
*   **Complexity Scoring**: Highlight complex pipelines based on function counts.
*   **Detailed Guide**: [Complete Feature #2 Documentation](docs/FEATURE_2_CONFIGURATION_ANALYSIS.md)
*   **Quick Reference**: [5-Minute Guide](FEATURE_2_QUICK_REFERENCE.md)

## 📡 API Reference

We maintain local copies of the Cribl API documentation for reference during development:

*   [Cribl API Introduction](docs/cribl_api_intro.md)
*   [Authentication](docs/cribl_api_authentication.md)
*   [Update Configurations](docs/cribl_api_update_configs.md)
*   [OpenAPI Definition (v4.15.1)](docs/cribl-apidocs-4.15.1-1b453caa.yml)

## 🗺️ Project Planning

*   **[Feature Roadmap](FEATURES.md)**: A list of potential future enhancements.
*   **[Project Structure](PROJECT_STRUCTURE.md)**: A visual guide to the repository's directory and file organization.

## 🤖 Agent Instructions

*   **[AGENTS.md](AGENTS.md)**: Instructions and context for AI agents working on this repository.
