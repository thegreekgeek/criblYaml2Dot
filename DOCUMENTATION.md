# Cribl Pipeline Visualizer - Documentation Index

Welcome to the documentation for the **Cribl Pipeline Visualizer**. This repository provides a dynamic, graphical representation of Cribl Stream pipelines using Graphviz and the Cribl Stream API.

Below is an index to help you navigate our documentation resources.

---

## 🏗️ Architecture & Core Logic

*   **[Architecture Overview](docs/ARCHITECTURE.md)**: A high-level view of the system, including components (Flask, Cribl API Client, Graph Generator), data flow, and deployment strategy.
*   **[Code Reference](docs/API/CODE_REFERENCE.md)**: Detailed technical documentation covering the core logic: `app.py`, `cribl_api.py`, `graph_generator.py` (including node styling and complexity scoring).

---

## 🎯 Features

Explore specific functionality and the reasoning behind visual representations in the graph:
*   **[Feature 1: Observability and Metrics Overlay](docs/FEATURES/FEATURE_1/INDEX.md)**: Details on real-time metrics, EPS overlays, and health-based node coloring.
*   **[Feature 2: Configuration Analysis and Validation](docs/FEATURES/FEATURE_2/INDEX.md)**: Details on detecting orphaned inputs/outputs, disabled components, and complexity scoring.

---

## 🔌 API Documentation

If you are modifying the `CriblAPI` client or interacting directly with the API, refer to these local copies of the official documentation:
*   **[Introduction to Cribl API](docs/API/cribl_api_intro.md)**
*   **[Authentication Methods](docs/API/cribl_api_authentication.md)**
*   **[Updating Configurations](docs/API/cribl_api_update_configs.md)**
*   **[OpenAPI Definition](docs/API/cribl-apidocs-4.15.1-1b453caa.yml)**

*(Note: For the most up-to-date documentation, always refer to the [official Cribl docs](https://docs.cribl.io/).)*

---

## 📝 Planning & Implementation

*   **[Features Planning](docs/PLANNING/FEATURES.md)**: List of planned features.
*   **[Feature Feasibility Analysis](docs/PLANNING/FEATURE_FEASIBILITY.md)**: Analysis of API capabilities related to proposed features.
*   **[Project Delivery Summary](docs/IMPLEMENTATION/DELIVERY_SUMMARY.md)**: Implementation wrap-ups.
*   **[Project Structure](docs/IMPLEMENTATION/PROJECT_STRUCTURE.md)**: Outlines of the code hierarchy.

---

## 🛠️ Contributing & Development

*   **[Contributing Guidelines](CONTRIBUTING.md)**: Instructions on setting up your dev environment, running tests, and submitting PRs.
*   **[Agent Instructions](AGENTS.md)**: Context and explicit directives for AI agents working on this repository.
