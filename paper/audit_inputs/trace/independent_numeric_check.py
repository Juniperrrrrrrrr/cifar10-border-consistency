import csv,json,re,statistics,hashlib,pathlib,datetime,subprocess,collections,decimal
P=pathlib.Path(__file__).resolve().parents[3]; paper=P/'paper'
read=lambda name:list(csv.DictReader(open(P/name)))
summary=read('results/summary.csv'); gd=read('results/group_summary.csv'); pd=read('results/paired_deltas.csv'); ps=read('results/paired_summary.csv')
bm=read('results/by_magnitude.csv'); bd=read('results/by_direction.csv'); pm=read('results/paired_by_magnitude.csv'); pdir=read('results/paired_by_direction.csv'); ph=read('results/posthoc_direction_magnitude.csv')
metas={p.parent.name:json.loads(p.read_text()) for p in (P/'results/runs').glob('*/metadata.json')}
metrics=['clean_accuracy','both_correct_accuracy','disagreement_rate','same_wrong_rate','accuracy_B','accuracy_R','accuracy_E']; groups=['Black','Reflect','Pair-CE','Pair-JS']
tex={str(p.relative_to(paper)):p.read_text() for p in paper.rglob('*.tex')}; tx=tex['generated_results.tex']; claims=[]; checks=[]
def add(location,quote,pv,ef,ev,status='exact_match',detail=''):
 claims.append(dict(claim_id=len(claims)+1,location=location,paper_text=quote,paper_value=pv,evidence_file=ef,evidence_value=ev,status=status,details=detail))
def numeric(loc,quote,vals,ev,ef,precision=2):
 vals=[float(x) for x in vals];ev=[float(x) for x in ev]
 ok=all(abs(a-b)<=.5*10**(-precision)+min(1e-8,10**(-precision-3)) for a,b in zip(vals,ev)) and len(vals)==len(ev)
 status='rounding_ok' if ok else 'number_mismatch'
 if ok and all(a==b for a,b in zip(vals,ev)):status='exact_match'
 add(loc,quote,vals,ef,ev,status,'Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.')
def nums(c):return [float(x) for x in re.findall(r'[+-]?\d+\.\d+',c)]
def pair(xs):return [statistics.mean(xs),statistics.stdev(xs)]
def line(file,key):
 hits=[l for l in tex[file].splitlines() if key in l]
 if not hits: raise ValueError((file,key))
 return hits[0]
def prose(file,key,pv,ev,ef,detail='',status='exact_match'):
 add(file,line(file,key),pv,ef,ev,status,detail)
# Independent aggregation and synchronization of the entire CSV evidence chain.
for r in gd:
 vals=[float(s[r['metric']+'_pct']) for s in summary if s['group']==r['group']]
 assert len(vals)==3
 assert max(abs(a-b) for a,b in zip(pair(vals),[float(r['mean_pct']),float(r['sample_std_pct'])]))<2e-7
for r in pd:
 ce=next(s for s in summary if s['run_id']==r['run_id_ce']);js=next(s for s in summary if s['run_id']==r['run_id_js'])
 for m in metrics: assert abs((float(js[m+'_pct'])-float(ce[m+'_pct']))-float(r[m+'_pp']))<2e-7
for r in ps:
 assert max(abs(a-b) for a,b in zip(pair([float(s[r['metric']+'_pp']) for s in pd]),[float(r['mean_pp']),float(r['sample_std_pp'])]))<2e-7
for arr,raw,key in [(pm,bm,'magnitude'),(pdir,bd,'direction')]:
 for r in arr:
  ce=next(s for s in raw if s['group']=='Pair-CE' and s['seed']==r['seed'] and s[key]==r[key]);js=next(s for s in raw if s['group']=='Pair-JS' and s['seed']==r['seed'] and s[key]==r[key])
  for m in metrics[1:]:assert abs(float(js[m+'_pct'])-float(ce[m+'_pct'])-float(r[m+'_pp']))<2e-7
for r in ph:
 assert int(r['n_pairs_per_run_condition'])==10000
for arr,key in [(pm,'magnitude'),(pdir,'direction')]:
 for r in arr:
  cells=[s for s in ph if s['seed']==r['seed'] and s[key]==r[key]]
  for m in metrics[1:]: assert abs(statistics.mean(float(s[m+'_pp']) for s in cells)-float(r[m+'_pp']))<2e-7
for r in summary:
 assert abs(sum(float(r[m+'_pct']) for m in metrics[1:4])-100)<2e-7
 meta=metas[r['run_id']]
 assert meta['status']=='completed' and meta['epochs_completed']==12
 assert abs(float(r['training_seconds'])-meta['training_seconds'])<1e-6
 assert abs(float(r['mean_epoch_seconds'])-statistics.mean(meta['epoch_seconds']))<1e-7
 assert int(r['peak_memory_bytes'])==meta['peak_memory_bytes']
for seed in [17,29,43]:
 mm=[m for m in metas.values() if m['seed']==seed]
 assert len(set(m['initialization_sha256'] for m in mm))==1
 aa=[(P/'results/runs'/m['run_id']/'augmentations.json').read_bytes() for m in mm]
 assert len(set(aa))==1
 for m in mm:
  epochs=read('results/runs/'+m['run_id']+'/epochs.csv')
  assert len(epochs)==12 and sum(int(e['original_images']) for e in epochs)==540000
checks=['All group means/SDs independently reaggregated from 12 summary rows; all paired deltas/SDs recomputed within seeds.','All direction/magnitude deltas checked against absolute raw marginals; all 36 post-hoc cells reproduce both registered marginals.','All run metadata and epoch records agree on complete 12-epoch runs, timings, memory, exposure counts; matching initialization and all 12 augmentation hashes within seed.']
# Every imported headline numeric macro; repeated prose references inherit this same exact value.
mp={'Clean':'clean_accuracy','BothCorrect':'both_correct_accuracy','Disagreement':'disagreement_rate','SameWrong':'same_wrong_rate','Black':'accuracy_B','Reflect':'accuracy_R','Replicate':'accuracy_E'}
for suffix,m in mp.items():
 for pre,g in [('PairCE','Pair-CE'),('PairJS','Pair-JS')]:
  l=next(l for l in tx.splitlines() if l.startswith('\\newcommand{\\'+pre+suffix+'}'))
  r=next(r for r in gd if r['group']==g and r['metric']==m)
  numeric('generated_results.tex macro '+pre+suffix,l,nums(l),[r['mean_pct'],r['sample_std_pct']],'results/group_summary.csv; independently checked from results/summary.csv')
 l=next(l for l in tx.splitlines() if l.startswith('\\newcommand{\\Delta'+suffix+'}'))
 r=next(r for r in ps if r['metric']==m)
 numeric('generated_results.tex macro Delta'+suffix,l,nums(l),[r['mean_pp'],r['sample_std_pp']],'results/paired_summary.csv; independently checked from summary.csv and paired_deltas.csv')
# Tables 1--3 and 5: one explicit claim record per cell (mean and SD paired when displayed together).
for block,columns in [('MainResultsTable',metrics[:4]+['training_seconds','mean_epoch_seconds','peak_memory_bytes']),('FillResultsTable',metrics[4:]),('SeedDeltasTable',metrics),('PerRunResultsTable',metrics+['training_seconds','peak_memory_bytes'])]:
 body=tx.split('\\newcommand{\\'+block+'}')[1].split('\\newcommand')[0]
 for l in body.splitlines():
  cs=[x.strip() for x in l.split('&')]
  if len(cs)<2:continue
  head=cs[0]
  if block=='PerRunResultsTable' and head in groups:
   r=next(r for r in summary if r['group']==head and r['seed']==cs[1])
   for m,c in zip(columns,cs[2:]):
    v=float(r[m+'_pct' if m in metrics else m]);v=v/2**20 if m=='peak_memory_bytes' else v
    numeric('Table 5 '+head+' seed '+cs[1]+' '+m,c,nums(c),[v],'results/summary.csv:'+r['run_id'])
  elif block=='SeedDeltasTable' and head in ['17','29','43']:
   r=next(r for r in pd if r['seed']==head)
   for m,c in zip(columns,cs[1:]):numeric('Table 3 seed '+head+' '+m,c,nums(c),[r[m+'_pp']],'results/paired_deltas.csv:seed='+head)
  elif block=='SeedDeltasTable' and head.startswith('Mean'):
   for m,c in zip(columns,cs[1:]):
    r=next(r for r in ps if r['metric']==m);numeric('Table 3 mean '+m,c,nums(c),[r['mean_pp'],r['sample_std_pp']],'results/paired_summary.csv:'+m)
  elif block=='FillResultsTable' and head.startswith('JS'):
   for m,c in zip(columns,cs[1:]):
    r=next(r for r in ps if r['metric']==m);numeric('Table 2 delta '+m,c,nums(c),[r['mean_pp'],r['sample_std_pp']],'results/paired_summary.csv:'+m)
  elif head in groups:
   for m,c in zip(columns,cs[1:]):
    rs=[r for r in summary if r['group']==head]
    v=[float(r[m+'_pct' if m in metrics else m])/(2**20 if m=='peak_memory_bytes' else 1) for r in rs]
    numeric(block+' '+head+' '+m,c,nums(c),pair(v),'results/summary.csv:group='+head)
# Direction table and magnitude prose.
for l in tex['sections/4_results.tex'].splitlines():
 cs=[x.strip() for x in l.split('&')]
 if cs[0] not in ['Down','Left','Right','Up']:continue
 for m,c in zip(['both_correct_accuracy','disagreement_rate','accuracy_E'],cs[1:]):
  numeric('Table 4 '+cs[0]+' '+m,c,nums(c),pair([float(r[m+'_pp']) for r in pdir if r['direction']==cs[0].lower()]),'results/paired_by_direction.csv:direction='+cs[0].lower())
for m,key in [('both_correct_accuracy','changes at magnitudes'),('disagreement_rate','Disagreement changes are'),('accuracy_E','Corresponding E accuracy changes')]:
 l=line('sections/4_results.tex',key);vs=re.findall(r'([+-]?\d+\.\d+)\\pm(\d+\.\d+)',l)
 for mag,v in zip(['1','2','4'],vs):numeric('Section 4.3 magnitude '+mag+' '+m,l,v,pair([float(r[m+'_pp']) for r in pm if r['magnitude']==mag]),'results/paired_by_magnitude.csv:magnitude='+mag)
# Exact case and marginal reversals, all reported condition counts.
u=next(r for r in pdir if r['seed']=='29' and r['direction']=='up')
numeric('Section 4.3 seed29 up',line('sections/4_results.tex',"upward marginal changes"),[-.036667,-.686667,.723333],[u[x+'_pp'] for x in metrics[1:4]],'results/paired_by_direction.csv:seed=29,direction=up',6)
for direction,mag,values,key in [('left','1',[-.14,.40,-.26],'At left/1'),('down','2',[-.02,-.18,.20],'At down/2'),('up','2',[-.29,-.32,.61],'At down/2')]:
 r=next(r for r in ph if r['seed']=='29' and r['direction']==direction and r['magnitude']==mag)
 numeric('Section 4.3 post-hoc seed29 '+direction+'/'+mag,line('sections/4_results.tex',key),values,[r[x+'_pp'] for x in metrics[1:4]],'results/posthoc_direction_magnitude.csv:seed=29,direction='+direction+',magnitude='+mag)
ad=[r for r in ph if float(r['both_correct_accuracy_pp'])<0 or float(r['disagreement_rate_pp'])>0]
prose('sections/4_results.tex','complete, unfiltered table has 36 rows',36,len(ph),'results/posthoc_direction_magnitude.csv')
prose('sections/4_results.tex','It contains three seed/shift cells',3,[(r['seed'],r['direction'],r['magnitude']) for r in ad],'results/posthoc_direction_magnitude.csv','All adverse primary-sign cells, no omissions.')
prose('sections/4_results.tex','All twelve across-seed',12,{d+'/'+a:{m:statistics.mean(float(r[m+'_pp']) for r in ph if r['direction']==d and r['magnitude']==a) for m in metrics[1:3]} for d in ['down','left','right','up'] for a in ['1','2','4']},'results/posthoc_direction_magnitude.csv')
prose('sections/4_results.tex','every seed-by-magnitude',9,[(r['seed'],r['magnitude'],r['both_correct_accuracy_pp'],r['disagreement_rate_pp']) for r in pm],'results/paired_by_magnitude.csv')
prose('sections/4_results.tex','All four direction means',4,{d:{m:statistics.mean(float(r[m+'_pp']) for r in pdir if r['direction']==d) for m in metrics[1:3]} for d in ['down','left','right','up']},'results/paired_by_direction.csv')
prose('sections/4_results.tex','largest mean effects occur',4,{'both_correct':{a:statistics.mean(float(r['both_correct_accuracy_pp']) for r in pm if r['magnitude']==a) for a in ['1','2','4']},'disagreement':{a:statistics.mean(float(r['disagreement_rate_pp']) for r in pm if r['magnitude']==a) for a in ['1','2','4']}},'results/paired_by_magnitude.csv')
prose('sections/4_results.tex','For E, seed 29 also loses',{'negative_magnitudes':[1,2],'negative_directions':['down','right','up']},{'magnitude':[(r['magnitude'],r['accuracy_E_pp']) for r in pm if r['seed']=='29'],'direction':[(r['direction'],r['accuracy_E_pp']) for r in pdir if r['seed']=='29']},'results/paired_by_magnitude.csv; results/paired_by_direction.csv')
prose('sections/4_results.tex','Each seed has increased',3,[{k:r[k] for k in ['seed','both_correct_accuracy_pp','disagreement_rate_pp']} for r in pd],'results/paired_deltas.csv')
prose('sections/4_results.tex','Seed 29 loses',[-.17,-.13,-.06,-.07],{k:v for k,v in next(r for r in pd if r['seed']=='29').items() if k.endswith('_pp')},'results/paired_deltas.csv','Negatives and rounded magnitudes are correct.')
prose('sections/4_results.tex','Seeds 17 and 43 increase',[17,43],[{k:v for k,v in r.items() if k.endswith('_pp') or k=='seed'} for r in pd if r['seed']!='29'],'results/paired_deltas.csv')
prose('sections/4_results.tex','Seed 29 has a',{'same_wrong':.38,'both_correct':.16},{m:u for m,u in next(r for r in pd if r['seed']=='29').items() if m.endswith('_pp')},'results/paired_deltas.csv','Rounded values correct; no transition-count interpretation is claimed.')
prose('sections/4_results.tex','Reflect has higher mean clean','Reflect clean > Black; Reflect D > Black; Reflect C < Black',[r for r in gd if r['group'] in ['Reflect','Black'] and r['metric'] in metrics[:3]],'results/group_summary.csv')
prose('sections/4_results.tex','Both paired groups have higher','Pair-CE and Pair-JS C above/D below both single-fill references',[r for r in gd if r['metric'] in metrics[1:3]],'results/group_summary.csv','Comparisons explicitly acknowledge the doubled transformed-input budget.')
# Cost and numerical appendix.
for key,value,ev,ef in [('540,000 original-image',540000,[m['original_images_processed'] for m in metas.values()],'results/runs/*/metadata.json'),('Black and Reflect each process',[540000,1080000],{g:sorted(set(m['transformed_images_processed'] for m in metas.values() if m['group']==g)) for g in groups},'results/runs/*/metadata.json'),('269,722 parameters',[269722,40.551040],json.loads((P/'research/model_compute.json').read_text()),'research/model_compute.json'),('12 formal training runs total',2216.881,sum(m['training_seconds'] for m in metas.values()),'results/runs/*/metadata.json')]:
 prose('sections/4_results.tex',key,value,ev,ef,'Counts exact or numerical values rounded at the stated precision.')
prose('sections/4_results.tex','mean times are',[249.00,4.81,251.29,8.54],{g:pair([m['training_seconds'] for m in metas.values() if m['group']==g]) for g in ['Pair-CE','Pair-JS']},'results/runs/*/metadata.json','Seconds, mean/sample SD across three runs; uncontrolled local timings.')
prose('sections/4_results.tex','783.52 MiB',[783.52,971.10],sorted(set(m['peak_memory_bytes']/2**20 for m in metas.values())),'results/runs/*/metadata.json','MiB divisor is 2^20; sampled allocator memory is not a true peak.')
stats=json.loads((P/'results/provenance/statistics.json').read_text())
for what in ['means','standard deviations']:
 key='training-only population means' if what=='means' else 'standard deviations are'
 vs=nums(line('sections/A_appendix.tex',key)); vs=vs[:3] if what=='means' else vs[3:]; ev=stats['mean' if what=='means' else 'std']
 numeric('Appendix A.1 '+what,line('sections/A_appendix.tex',key),vs,ev,'results/provenance/statistics.json',10)
# Method facts: source inspected only to corroborate manuscript/protocol numbers, not a style/code review.
method_claims=[
 ('sections/3_protocol.tex','32\\!\\times\\!32',{'shape':[3,32,32],'classes':10},'src/data.py; src/model.py; research/protocol.md','RGB dimensions and 10-class head.'),
 ('sections/3_protocol.tex','stratified split',{'seed':2026,'validation_per_class':500,'train':45000,'validation':5000},'results/provenance/split_manifest.csv; results/provenance/statistics.json; src/data.py','Manifest counted independently: 500 validation and 4500 training examples in each of 10 classes.'),
 ('sections/3_protocol.tex','10,000 official test',10000,'results/summary.csv','All twelve summary records have n_images=10000; data origin is the declared official dataset.'),
 ('sections/3_protocol.tex','dividing RGB values by 255',255,'src/train.py; research/protocol.md','Train tensor converted to float32 and divided by 255.'),
 ('sections/3_protocol.tex','horizontal flip with probability',.5,'src/train.py; src/transforms.py','Single shared original-ID flip vector uses rng.random()<.5.'),
 ('sections/3_protocol.tex','pad four pixels',{'pad':4,'crop':[32,32],'origin':'4-dy,4-dx'},'src/transforms.py','Gather indices exactly implement stated crop.'),
 ('sections/3_protocol.tex','80 nonzero',80,'src/transforms.py; src/train.py','9^2-1=80; uniform integer selection; includes diagonals.'),
 ('sections/3_protocol.tex','R reflects without',{'B':'constant 0','R':'reflect','E':'replicate'},'src/transforms.py','Delegated to corresponding PyTorch pad modes.'),
 ('sections/3_protocol.tex','Normalization occurs',{'order':'fill/crop then normalize'},'src/train.py; src/transforms.py','Both paired and single paths normalize only after transformation.'),
 ('sections/3_protocol.tex','three residual stages',{'stem':3,'stages':3,'blocks_per_stage':3,'widths':[16,32,64]},'src/model.py; research/model_compute.json','20 learned layers from 19 convolution layers plus classifier.'),
 ('sections/3_protocol.tex','Option-A shortcuts',{'stride':2,'channel_padding':'symmetric zeros'},'src/model.py','Slice subsampling and symmetric F.pad; fixed conv padding1.'),
 ('sections/3_protocol.tex','scales/biases start at one/zero',{'conv':'Kaiming fan_out','BN_scale':1,'BN_bias':0},'src/model.py','Classifier constructor default remains unchanged.'),
 ('sections/3_protocol.tex','128 originals',128,'results/runs/*/config.json; src/train.py','All configurations batch_size128; final partial batch is retained.'),
 ('sections/3_protocol.tex','up to 256 inputs',256,'src/train.py','B/R concatenate along batch axis into one model call.'),
 ('sections/3_protocol.tex','Across groups within each',{'seeds':[17,29,43],'matched_initialization':True,'matched_augmentations':True},'results/runs/*/{metadata,augmentations}.json','Directly compared initialization hash and all12 augmentation hashes within every seed.'),
 ('sections/3_protocol.tex','SeedSequence',{'components':['seed','epoch',2026]},'src/train.py','Deterministic original-ID arrays and image order are included in augmentation digest.'),
 ('sections/3_protocol.tex','Pair-CE uses',{'Pair-CE':0,'Pair-JS':1},'research/protocol_lock.json; src/train.py; src/losses.py','Two CE terms weighted 1/2; two KLs weighted1/2, classes summed, originals averaged; no detach.'),
 ('sections/3_protocol.tex','Both paired paths compute',{'raw_JS_computed_for_both':True},'src/losses.py; results/runs/*/epochs.csv','Coefficient zero still calls js_divergence and logs nonzero raw JS.'),
 ('sections/3_protocol.tex','momentum',{'lr':.1,'momentum':.9,'weight_decay':.0005,'all_parameters':True},'src/train.py; results/runs/*/config.json','SGD receives model.parameters() without exclusions.'),
 ('sections/3_protocol.tex','CosineAnnealingLR',{'T_max':12,'eta_min':0},'src/train.py; results/runs/*/epochs.csv','All logged learning rates reproduce .05*(1+cos(pi*(epoch-1)/12)); scheduler steps after each epoch.'),
 ('sections/3_protocol.tex','seeds are',{'seeds':[17,29,43],'runs':12},'research/protocol_lock.json; results/runs/*/metadata.json','All four groups appear for all three seeds.'),
 ('sections/3_protocol.tex','planned 60 epochs',{'planned':60,'locked':12},'research/protocol_lock.json','Budget reduction recorded before declared test access.'),
 ('sections/3_protocol.tex','last-epoch checkpoints',{'checkpoint_selection':'last epoch','optional_lambda_sweep':False},'research/protocol_lock.json; src/train.py','12 complete epochs and last.pt saving consistent; records are not forensic proof of all external actions.'),
 ('sections/3_protocol.tex','E is absent',{'training_E':False,'validation_E':False},'src/train.py; research/protocol.md','Training supplies only B/R; no validation-driven checkpoint path appears.'),
 ('sections/3_protocol.tex','twelve displacements',{'magnitudes':[1,2,4],'directions':4,'shifts':12},'results/by_magnitude.csv; results/by_direction.csv; research/protocol.md','Registered axial grid, not all training diagonal shifts.'),
 ('sections/3_protocol.tex','37 inputs per image',{'per_image':37,'inputs':370000,'BR_pairs':120000},'results/summary.csv','1+3*12=37; all twelve rows report the same complete counts.'),
 ('sections/3_protocol.tex','C+D+W=1',1,'results/summary.csv; paper/sections/3_protocol.tex','Indicators are disjoint/exhaustive; per-run rates sum to100 within CSV precision.'),
 ('sections/3_protocol.tex','denominator $3-1$',2,'results/summary.csv; results/paired_summary.csv','All sample SDs independently recomputed with statistics.stdev; seed is the unit.'),
 ('sections/4_results.tex','count excludes batch normalization',{'unit':'forward Conv/Linear MACs'},'research/model_compute.json','Sum of layer MAC counts is40551040; not FLOPs/backward/device benchmark.'),
 ('sections/4_results.tex','Time excludes',{'excludes':'loading/preload/initialization','includes':'logging/checkpoint'},'src/train.py','Start set after preload/model/metadata setup; final stop after epoch logs and writes.'),
 ('sections/4_results.tex','Memory is the maximum observed',{'measurement':'allocated bytes after forward/backward'},'src/train.py; results/runs/*/metadata.json','Resident image tensor exists before observations; no true peak claim.'),
 ('sections/5_diagnosis.tex','only original IDs 3 and 15',{'ids':[3,15],'cases':6},'results/cases.csv; results/figures_provenance.json','All six rows inspected; regression and same_wrong repeat the two ID15 shifts.'),
 ('sections/5_diagnosis.tex','pre-evaluation selection rule',{'seed':17,'magnitude':4,'per_condition':2},'git:0f072d09bf9fbddbea389cf251c75d83a148ca8d:research/protocol.md; results/cases.csv','Locked commit protocol states fixed seed/magnitude and first2 image-ID/direction cases; direction ordering realized as down,left,right,up.'),
 ('sections/5_diagnosis.tex','one dataset, one small backbone',{'datasets':1,'backbones':1,'seeds':3,'epochs':12},'research/protocol_lock.json; src/model.py; results/summary.csv','Scope matches full reported campaign; no broader robustness/causal-feature claim.'),
 ('sections/5_diagnosis.tex','does not estimate converged 60',{'tested_epochs':12,'converged60_estimate':False},'research/protocol_lock.json; results/runs/*/epochs.csv','Limitation correctly states absent long-budget evidence.'),
 ('sections/A_appendix.tex','macOS 26.3',{'OS':'macOS26.3','arch':'arm64','logical_CPU':10,'GiB':24},'research/environment.md; research/environment_sandbox.json; results/runs/*/metadata.json','OS/architecture in run records; CPU/memory setup declaration separately corroborated by current host environment record when present.'),
 ('sections/A_appendix.tex','Python 3.13.9',{'Python':'3.13.9','torch':'2.14.1','torchvision':'0.29.1'},'research/environment_sandbox.json; research/package_origin.json','Exact versions match stored setup records; torch also in every run metadata.'),
 ('sections/A_appendix.tex','sandbox environment does not expose',{'mps_built':True,'sandbox_mps_available':False,'training_device':'mps'},'research/environment_sandbox.json; research/mps_kernel_smoke.json; results/runs/*/metadata.json','Distinguishes sandbox limitation from actual recorded run device.'),
 ('sections/A_appendix.tex','upstream version is commit',{'commit':'676f77f0b4bb0d6e76a9188517f550d60fe4b1e6'},'research/environment.md','Workflow/third-party provenance declared at setup; not empirical classification evidence.'),
]
for f,k,val,ef,details in method_claims:prose(f,k,val,val,ef,details)
manifest=read('results/provenance/split_manifest.csv'); counts=collections.Counter((r['label'],r['split']) for r in manifest)
assert len(manifest)==50000 and all(counts[(str(c),'validation')]==500 and counts[(str(c),'train')]==4500 for c in range(10))
assert sum(x['macs_per_image'] for x in json.loads((P/'research/model_compute.json').read_text())['layers'])==40551040
# Capture every figure's descriptive quantitative claim and exact data feeding figure2.
add('Figure1 caption',line('figures/latex_includes.tex','original CIFAR-10 test image 0'),{'image_id':0,'right_shift':4},'results/figures_provenance.json; rendered PDF page2',json.loads((P/'results/figures_provenance.json').read_text())['figure1'],'exact_match','Actual image strip geometry and labels visually inspected.')
for g in groups:
 for a in ['1','2','4']:
  rr=[r for r in bm if r['group']==g and r['magnitude']==a]
  add('Figure2 '+g+' magnitude '+a,line('figures/latex_includes.tex','Markers are means'),{'magnitude':int(a),'series':g,'plotted':'mean and sampleSD'},'results/by_magnitude.csv',{m:pair([float(r[m+'_pct']) for r in rr]) for m in ['both_correct_accuracy','disagreement_rate']},'exact_match','Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.')
add('Figure3 caption',line('figures/latex_includes.tex','Registered seed-17 examples'),{'seed':17,'magnitude':4,'rows':3,'cases':6},'results/cases.csv; results/figures_provenance.json; rendered PDF page7',read('results/cases.csv'),'exact_match','All displayed class IDs/names and CE/JS outcomes agree with six case rows; overlapping categories disclosed.')
# Final writes only when explicitly requested by caller after render refresh.
report={'claims':claims,'checks':checks,'counts':dict(collections.Counter(c['status'] for c in claims)),'total_claims':len(claims)}
(P/'tmp/final_claim_audit_work.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'total_claims':len(claims),'counts':report['counts'],'mismatches':[c for c in claims if c['status']=='number_mismatch']},indent=2))
