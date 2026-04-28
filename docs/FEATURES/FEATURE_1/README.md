# Feature #1: Observability and Metrics Overlay

This directory contains all documentation for Feature #1.

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| [FEATURE_1_METRICS_OVERLAY.md](FEATURE_1_METRICS_OVERLAY.md) | Complete feature guide |
| [FEATURE_1_QUICK_REFERENCE.md](FEATURE_1_QUICK_REFERENCE.md) | Visual reference & FAQs |
| [FEATURE_1_COMPLETE.md](FEATURE_1_COMPLETE.md) | Deployment readiness |

## 🎯 Quick Start

### To use Feature #1:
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
