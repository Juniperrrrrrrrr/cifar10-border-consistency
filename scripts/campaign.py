"""Execute a frozen local campaign sequentially; never alter the protocol."""
import argparse,json,subprocess,sys
from pathlib import Path

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--evaluate',action='store_true');args=parser.parse_args()
    lock=json.loads(Path('research/protocol_lock.json').read_text())
    if lock.get('locked') is not True:raise RuntimeError('Protocol is not locked')
    for config_path in lock['configs']:
        config=json.loads(Path(config_path).read_text());run_id=config['run_id']
        folder=Path('runs')/run_id
        metadata=folder/'metadata.json'
        if metadata.exists() and json.loads(metadata.read_text())['status']=='completed':
            if json.loads((folder/'config.json').read_text())!=config:raise RuntimeError('Completed config differs from lock')
            print('Already completed:',run_id,flush=True)
        else:
            subprocess.run([sys.executable,'-m','src.train','--config',config_path],check=True)
    # Deterministic audit before any test inference.
    for seed in lock['seeds']:
        folders=[Path('runs')/f'{g}-s{seed}' for g in ['pair-ce','pair-js']]
        records=[json.loads((f/'metadata.json').read_text()) for f in folders]
        assert records[0]['initialization_sha256']==records[1]['initialization_sha256']
        assert json.loads((folders[0]/'augmentations.json').read_text())==json.loads((folders[1]/'augmentations.json').read_text())
    print('All paired initialization/augmentation audits passed.',flush=True)
    if args.evaluate:
        for config_path in lock['configs']:
            config=json.loads(Path(config_path).read_text());run_id=config['run_id']
            output=Path('results/predictions')/f'{run_id}.csv.gz'
            if output.exists():
                print('Existing predictions (not overwritten):',output,flush=True);continue
            subprocess.run([sys.executable,'-m','src.evaluate','--checkpoint',f'runs/{run_id}/last.pt',
                            '--output',str(output),'--device',lock['device'],'--batch-size','500'],check=True)
        subprocess.run([sys.executable,'-m','src.analyze','--predictions','results/predictions','--output','results'],check=True)

if __name__=='__main__':main()
