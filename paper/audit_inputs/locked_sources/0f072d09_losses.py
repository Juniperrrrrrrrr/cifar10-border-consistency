"""Cross-entropy and symmetric, fully differentiable Jensen-Shannon loss."""

import math

import torch
import torch.nn.functional as F


def js_divergence(zb, zr):
    """Mean per-pair JS divergence in nats, summed over classes in float32.

    log(2p/(p+q)) = log(2) - softplus(log(q)-log(p)). This stable log-probability
    form is algebraically the KL-to-mixture definition, retains both gradients,
    and gives exactly zero when the two log-probability tensors are identical.
    """
    lp = F.log_softmax(zb.float(), dim=1)
    lq = F.log_softmax(zr.float(), dim=1)
    p, q = lp.exp(), lq.exp()
    log2 = math.log(2.0)
    kl_p = (p * (log2 - F.softplus(lq - lp))).sum(dim=1)
    kl_q = (q * (log2 - F.softplus(lp - lq))).sum(dim=1)
    return (0.5 * (kl_p + kl_q)).mean()


def pair_loss(zb, zr, y, coefficient=1.0):
    """Return (total, averaged CE, raw JS), with no branch detached."""
    ce = 0.5 * (F.cross_entropy(zb.float(), y) + F.cross_entropy(zr.float(), y))
    js = js_divergence(zb, zr)
    return ce + coefficient * js, ce, js
