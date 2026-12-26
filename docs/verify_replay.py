"""Verify recorded SmartLogix RL data. Run with Python 3 beside run.js and comparison22.jsonl."""
from pathlib import Path
import json
root = Path(__file__).parent
raw = (root/'run.js').read_text().strip()
run = json.loads(raw[len('const replay='):-1])
frames = run['poses']
assert len(frames)==722
blocked = {tuple(x) for x in run['warehouse']['blocked']}
prev = None
for tick, (_, _, _, fleet) in enumerate(frames):
    pos = [tuple(r[:2]) for r in fleet]
    assert len(set(pos))==4 and not blocked.intersection(pos), tick
    assert all(0<=x<24 and 0<=y<16 for x,y in pos), tick
    if prev:
        assert all(abs(a-x)+abs(b-y)<=1 for (a,b),(x,y) in zip(prev,pos)), tick
        assert not any(pos[i]==prev[j] and pos[j]==prev[i] for i in range(4) for j in range(i)), tick
    prev = pos
assert frames[-1][:3]==[90,0,17]
print(len(frames),'frames checked. Final deliveries, queue, replans:',frames[-1][:3])
for line in (root/'comparison22.jsonl').read_text().splitlines():
    d = json.loads(line)
    assert d['accepted']+d['fallback']==d['direct']+d['raw_incomplete']==d['episodes']==1000
    assert d['guarded_steps']==d['astar_steps']==14534
    print(d['model'],d['accepted']/10,'percent accepted',d['fallback'],'replaced')

