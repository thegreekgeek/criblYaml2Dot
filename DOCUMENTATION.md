# Cribl Pipeline Visualizer Documentation

Welcome to the central documentation index for the **Cribl Pipeline Visualizer**. This document provides an organized overview of all available documentation to help you understand, use, and contribute to the project.

## 🏗️ Architecture & Technical Reference

*   **[Architecture Overview](docs/ARCHITECTURE.md)**: High-level overview of the system architecture, including data flow, components (Flask App, Cribl API Client, Graph Generator), and deployment strategy.
*   **[Code Reference](docs/CODE_REFERENCE.md)**: Detailed technical documentation covering the internal logic of the application, including the `app.py`, `cribl_api.py`, and `graph_generator.py` modules.

## 🔌 API Reference

These documents provide details on how the application interacts with the Cribl Stream API, as well as general Cribl API reference material:

*   **[Cribl API Introduction](docs/cribl_api_intro.md)**: An introduction to the Cribl API endpoints and structures used by the visualizer.
*   **[Authentication](docs/cribl_api_authentication.md)**: Details on the authentication mechanisms supported by the Cribl API and implemented in our client.
*   **[Update Configurations](docs/cribl_api_update_configs.md)**: Documentation regarding configuration updates in Cribl via the API.
*   **[OpenAPI Definition](docs/cribl-apidocs-4.15.1-1b453caa.yml)**: The raw OpenAPI (Swagger) definition for the Cribl API version 4.15.1.

## 🎯 Features

The visualizer includes several key features designed to enhance observability and configuration management.

*   **[Feature Roadmap](FEATURES.md)**: A high-level list of potential and planned features for the project.
*   **[Feature Feasibility](FEATURE_FEASIBILITY.md)**: Analysis of the feasibility of proposed features.
*   **[Feature #1: Observability and Metrics Overlay](docs/FEATURES/FEATURE_1/README.md)**: Complete guide to the implementation of live traffic indicators (EPS) and health-based node coloring.
*   **[Feature #2: Configuration Analysis and Validation](docs/FEATURES/FEATURE_2/README.md)**: Complete guide to visual flagging of orphaned nodes, disabled elements, and pipeline complexity analysis.

## 🤝 Contributing & Development

*   **[Contributing Guidelines](CONTRIBUTING.md)**: Detailed instructions on setting up your local environment, running tests, and submitting pull requests.
*   **[Agents Documentation](AGENTS.md)**: Specific instructions and context relevant to AI agents working on this repository.
