"""Pixel-exact paired translations before normalization.

Positive dx moves content right; positive dy moves content down. All modes
share every retained source pixel. Padding is four pixels on all sides.
"""

import torch
import torch.nn.functional as F

SHIFTS = [(dx, dy) for dx in range(-4, 5) for dy in range(-4, 5)
          if (dx, dy) != (0, 0)]
_MODES = {"B": "constant", "R": "reflect", "E": "replicate"}


def _per_sample(value, n, device, dtype):
    value = torch.as_tensor(value, device=device, dtype=dtype)
    if value.ndim == 0:
        return value.expand(n)
    if value.shape != (n,):
        raise ValueError(f"Expected scalar or length-{n} vector; got {value.shape}")
    return value


def shift_batch(x, dx, dy, mode):
    """Translate NCHW images by offsets in [-4,4], preserving dtype/device.

    ``mode`` is B (black), R (reflect, no repeated edge), or E (replicate).
    Offsets can be scalars or length-N tensors. The output has the input size.
    """
    if x.ndim != 4:
        raise ValueError("Expected NCHW input")
    if mode not in _MODES:
        raise ValueError(f"Unknown fill {mode!r}; expected B, R, or E")
    n, channels, height, width = x.shape
    dx = _per_sample(dx, n, x.device, torch.long)
    dy = _per_sample(dy, n, x.device, torch.long)
    padded = F.pad(x, (4, 4, 4, 4), mode=_MODES[mode])
    rows = torch.arange(height, device=x.device)[None, :, None] + 4 - dy[:, None, None]
    cols = torch.arange(width, device=x.device)[None, None, :] + 4 - dx[:, None, None]
    indices = (rows * (width + 8) + cols).reshape(n, 1, height * width)
    return padded.flatten(2).gather(2, indices.expand(-1, channels, -1)).reshape_as(x)


def paired_views(x, flips, dx, dy):
    """Sample nothing: use the supplied shared flip/offset to produce B and R."""
    flips = _per_sample(flips, x.shape[0], x.device, torch.bool)
    flipped = torch.where(flips[:, None, None, None], x.flip(-1), x)
    return shift_batch(flipped, dx, dy, "B"), shift_batch(flipped, dx, dy, "R")


def normalize(x, mean, std):
    """Normalize after translation using saved training-only channel moments."""
    mean = torch.as_tensor(mean, dtype=x.dtype, device=x.device).reshape(1, -1, 1, 1)
    std = torch.as_tensor(std, dtype=x.dtype, device=x.device).reshape(1, -1, 1, 1)
    return (x - mean) / std
