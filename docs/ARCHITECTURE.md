# Architecture Overview

This document provides a high-level overview of the Cribl Pipeline Visualizer architecture.

## System Components

1.  **Flask Application (`app.py`)**: The main web server that provides the user interface. It handles routing, caching, and serving the generated graph.
2.  **Cribl API Client (`cribl_api.py`)**: A wrapper around the Cribl REST API. It handles authentication, error handling, and fetching the necessary configuration and status data.
3.  **Graph Generator (`graph_generator.py`)**: The core logic component that transforms the raw API data into a Graphviz representation. It calculates metrics overlays, identifies orphan nodes, and scores pipeline complexity.

## Data Flow

1.  A user requests the main page (`/`) of the Flask application.
2.  The Flask application checks its cache for a recently generated graph.
    *   If a cached graph exists and is not expired, it serves it immediately.
3.  If the cache is empty or expired, the application initializes the `CriblAPI` client.
4.  The `CriblAPI` client fetches configuration data (sources, destinations, pipelines) and status data (metrics, health) from the Cribl Stream instance.
5.  The fetched data is passed to the `graph_generator.py` module.
6.  The Graph Generator processes the data, applying styling rules for metrics, disabled states, and complexity, and generates a Graphviz `Digraph` object.
7.  The Graph Generator renders the `Digraph` object to an SVG string.
8.  The Flask application caches the generated SVG string and serves it to the user.

## Deployment Strategy

The application is designed to be easily deployable using Docker.

*   `Dockerfile`: Defines the application's container image, including system dependencies like Graphviz.
*   `docker-compose.yml`: Provides a simple way to start the application with its required configuration variables.
