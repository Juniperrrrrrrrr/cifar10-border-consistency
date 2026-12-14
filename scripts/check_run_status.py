"""Compact live status without reading held-out data."""
import csv,json
from pathlib import Path
lock=json.loads(Path('research/protocol_lock.json').read_text())
completed=[];active=[]
for item in lock['configs']:
 config=json.loads(Path(item).read_text());folder=Path('runs')/config['run_id']
 metadata=folder/'metadata.json'
 if not metadata.exists():continue
 record=json.loads(metadata.read_text())
 if record['status']=='completed':completed.append(config['run_id'])
 else:
  log=folder/'epochs.csv'
  rows=list(csv.DictReader(log.open())) if log.exists() else []
  active.append({'run_id':config['run_id'],'epoch':rows[-1]['epoch'] if rows else 0,'status':record['status']})
print(json.dumps({'completed':len(completed),'total':len(lock['configs']),'completed_ids':completed,'active':active,'final_prediction_files':len(list(Path('results/predictions').glob('*.csv.gz')))},ensure_ascii=False))
