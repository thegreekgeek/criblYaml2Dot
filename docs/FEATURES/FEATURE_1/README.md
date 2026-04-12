# Feature 1: Observability & Metrics Overlay

This directory contains all documentation for Feature 1.
This feature adds visual indicators of pipeline health, throughput (EPS), and component status directly onto the graph visualization.

## Documentation Files
- [Feature 1 Quick Reference](FEATURE_1_QUICK_REFERENCE.md): A concise overview of Feature 1.
- [Feature 1 Complete Guide](FEATURE_1_COMPLETE.md): Comprehensive details about the feature implementation and capabilities.
- [Feature 1 Metrics Overlay](FEATURE_1_METRICS_OVERLAY.md): Metrics overview.

## 🎯 Quick Start

### To use Feature 1:
```python
from cribl_api import get_cached_api_client
from graph_generator import generate_graph

api_client = get_cached_api_client()
dot = generate_graph(api_client)  # Feature #1 included!
svg = dot.pipe(format="svg").decode("utf-8")
```

### What it does:
- 📊 Live EPS metrics on nodes and edges
- 🎨 Health-based node coloring (red/yellow/green)
- 📈 Dynamic edge styling by throughput

---

**Status:** ✅ Complete & Production Ready
