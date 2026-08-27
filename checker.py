import os
import requests

INPUT = 'configs/config.txt'
OUTPUT = 'checked/config.txt'

os.makedirs('checked', exist_ok=True)

def test_node(node):
    # Placeholder. Add Xray tunnel startup and SOCKS5 testing here.
    try:
        r = requests.get('https://www.gstatic.com/generate_204', timeout=5)
        return r.status_code in (200, 204)
    except:
        return False

alive = []

with open(INPUT, encoding='utf-8') as f:
    nodes = f.readlines()

for node in nodes:
    node = node.strip()
    if not node or node.startswith('#'):
        continue
    print('Testing:', node[:80])
    if test_node(node):
        alive.append(node)

with open(OUTPUT, 'w', encoding='utf-8') as f:
    f.write('\n'.join(alive))

print('Alive:', len(alive))
