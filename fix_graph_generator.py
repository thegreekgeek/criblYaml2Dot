import re

with open('graph_generator.py', 'r') as f:
    content = f.read()

# Fix disabled label
content = re.sub(r'f"\[D\] \{node_id\}"', r'f"[DISABLED] {node_id}"', content)

# Fix medium volume edge color
content = re.sub(r'return \{"color": "gold", "penwidth": "3"\}', r'return {"color": "orange", "penwidth": "3"}', content)

with open('graph_generator.py', 'w') as f:
    f.write(content)
