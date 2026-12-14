# Environment (validated 2026-12-14)

- macOS 26.3, Apple arm64; 10 logical CPU cores; 24 GiB unified memory.
- Existing Anaconda Python 3.13.9. Exact Python package versions: `requirements.txt`.
- PyTorch 2.14.1, torchvision 0.29.1; CUDA unavailable, Apple MPS built and available outside the execution sandbox.
- `research/environment_sandbox.json` reports MPS unavailable because the sandbox cannot expose Metal. Host kernel smoke, `research/mps_kernel_smoke.json`, actually ran forward/backward on MPS (5 synthetic steps); it is not classification evidence.
- About 510 GiB free disk at setup. Git, latexmk, pdflatex and xelatex found.
- Existing environment reused; no paid compute, cloud job, external notification, or model API was configured.
- ARIS upstream commit 676f77f0b4bb0d6e76a9188517f550d60fe4b1e6; CVPR author-kit tag `CVPR2026-v1(latex)`, commit 12909ae437f6dbc7435069cfdb4ca44c18e6a02f.
- Dataset download history is kept in research download logs; only an archive matching torchvision's official MD5 is accepted.
