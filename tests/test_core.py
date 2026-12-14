"""Deterministic checks for the experiment's core interfaces."""

import numpy as np
import pytest
import torch

from src.transforms import SHIFTS, normalize, paired_views, shift_batch


@pytest.fixture(autouse=True, scope="module")
def cpu_threads():
    previous = torch.get_num_threads()
    torch.set_num_threads(2)
    yield
    torch.set_num_threads(previous)


def test_package_spine():
    import src
    assert src.__doc__


def numpy_shift(x, dx, dy, mode):
    padded = np.pad(x, ((4, 4), (4, 4), (0, 0)), mode=mode)
    return padded[4-dy:4-dy+32, 4-dx:4-dx+32]


def test_all_translations_against_numpy_and_valid_pixels():
    image = np.random.default_rng(2026).random((32, 32, 3), dtype=np.float32)
    offsets = [(dx, dy) for dx in range(-4, 5) for dy in range(-4, 5)]
    x = torch.from_numpy(image.transpose(2, 0, 1)).unsqueeze(0).repeat(81, 1, 1, 1)
    dx = torch.tensor([item[0] for item in offsets])
    dy = torch.tensor([item[1] for item in offsets])
    yy, xx = np.indices((32, 32))
    outputs = {}
    for mode, np_mode in [("B", "constant"), ("R", "reflect"), ("E", "edge")]:
        outputs[mode] = shift_batch(x, dx, dy, mode).permute(0, 2, 3, 1).numpy()
        for i, (sx, sy) in enumerate(offsets):
            expected = numpy_shift(image, sx, sy, np_mode)
            np.testing.assert_array_equal(outputs[mode][i], expected)
            valid = (xx-sx >= 0) & (xx-sx < 32) & (yy-sy >= 0) & (yy-sy < 32)
            assert valid.sum() == (32-abs(sx))*(32-abs(sy))
            np.testing.assert_array_equal(outputs[mode][i][valid], image[yy[valid]-sy, xx[valid]-sx])
            if mode == "B":
                assert np.all(outputs[mode][i][~valid] == 0)
            if (sx, sy) == (0, 0):
                np.testing.assert_array_equal(outputs[mode][i], image)
    assert len(SHIFTS) == len(set(SHIFTS)) == 80
    assert (0, 0) not in SHIFTS


def test_sign_reflection_and_replication():
    x = torch.arange(32*32, dtype=torch.float32).reshape(1, 1, 32, 32)
    right = shift_batch(x, 2, 0, "B")
    assert torch.equal(right[..., 2:], x[..., :-2])
    assert torch.count_nonzero(right[..., :2]) == 0
    down = shift_batch(x, 0, 3, "B")
    assert torch.equal(down[:, :, 3:], x[:, :, :-3])
    reflect = shift_batch(x, 2, 0, "R")
    edge = shift_batch(x, 2, 0, "E")
    assert torch.equal(reflect[..., :2], x[..., [2, 1]])
    assert torch.equal(edge[..., :2], x[..., [0, 0]])


def test_paired_flip_and_normalization_order():
    x = torch.rand(2, 3, 32, 32)
    b, r = paired_views(x, [False, True], [2, -1], [0, 3])
    flipped = torch.stack([x[0], x[1].flip(-1)])
    assert torch.equal(b, shift_batch(flipped, [2, -1], [0, 3], "B"))
    assert torch.equal(r, shift_batch(flipped, [2, -1], [0, 3], "R"))
    mean, std = [0.4, 0.5, 0.6], [0.2, 0.3, 0.4]
    black = shift_batch(x, 4, 0, "B")
    norm = normalize(black, mean, std)
    assert torch.allclose(norm[:, :, :, :4], (-torch.tensor(mean)/torch.tensor(std))[None, :, None, None].expand(2, 3, 32, 4))
    assert torch.allclose(normalize(x, mean, std) * torch.tensor(std)[None, :, None, None] + torch.tensor(mean)[None, :, None, None], x, atol=1e-7)


def test_js_zero_symmetry_scale_and_extreme_logits():
    import math
    import torch.nn.functional as F
    from src.losses import js_divergence
    torch.manual_seed(17)
    a, b = torch.randn(7, 10), torch.randn(7, 10)
    assert js_divergence(a, a).item() == 0.0
    assert torch.equal(js_divergence(a, b), js_divergence(b, a))
    lp, lq = F.log_softmax(a, 1), F.log_softmax(b, 1)
    lm = torch.logaddexp(lp, lq) - math.log(2)
    reference = 0.5 * ((lp.exp()*(lp-lm)).sum(1) + (lq.exp()*(lq-lm)).sum(1)).mean()
    torch.testing.assert_close(js_divergence(a, b), reference, atol=1e-7, rtol=1e-6)
    opposite = js_divergence(torch.tensor([[10000., -10000.]]), torch.tensor([[-10000., 10000.]]))
    assert torch.isfinite(opposite)
    assert abs(opposite.item()-math.log(2)) < 1e-7
    assert js_divergence(a.half(), b.half()).dtype == torch.float32


def test_js_both_branch_gradients_and_swap_gradients():
    from src.losses import js_divergence
    torch.manual_seed(29)
    a = torch.randn(5, 10, requires_grad=True)
    b = torch.randn(5, 10, requires_grad=True)
    loss = js_divergence(a, b)
    ga, gb = torch.autograd.grad(loss, (a, b))
    assert torch.isfinite(ga).all() and torch.isfinite(gb).all()
    assert ga.abs().sum() > 0 and gb.abs().sum() > 0
    swapped_gb, swapped_ga = torch.autograd.grad(js_divergence(b, a), (b, a))
    torch.testing.assert_close(ga, swapped_ga)
    torch.testing.assert_close(gb, swapped_gb)


def test_lambda_zero_equals_pair_ce_and_pair_input_gradients():
    import torch.nn.functional as F
    from src.losses import pair_loss
    torch.manual_seed(43)
    a = torch.randn(9, 10, requires_grad=True)
    b = torch.randn(9, 10, requires_grad=True)
    y = torch.arange(9)
    total, ce, js = pair_loss(a, b, y, coefficient=0)
    reference = 0.5*(F.cross_entropy(a, y) + F.cross_entropy(b, y))
    assert torch.equal(total, ce) and torch.equal(total, reference)
    ga, gb = torch.autograd.grad(total, (a, b), retain_graph=True)
    ra, rb = torch.autograd.grad(reference, (a, b), retain_graph=True)
    assert torch.equal(ga, ra) and torch.equal(gb, rb)
    one, one_ce, one_js = pair_loss(a, b, y, coefficient=1)
    assert torch.equal(one, one_ce + one_js)
    assert one_js is not None and js is not None


def test_resnet20_shape_internal_padding_shortcuts_and_backward():
    from src.model import ResNet20, OptionAShortcut
    model = ResNet20()
    convolutions = [m for m in model.modules() if isinstance(m, torch.nn.Conv2d)]
    assert len(convolutions) == 19
    assert all(m.padding == (1, 1) and m.padding_mode == "zeros" for m in convolutions)
    assert sum(isinstance(m, OptionAShortcut) for m in model.modules()) == 2
    x = torch.randn(2, 3, 32, 32, requires_grad=True)
    output = model(x)
    assert output.shape == (2, 10)
    output.square().mean().backward()
    assert x.grad is not None and torch.isfinite(x.grad).all()
    shortcut = OptionAShortcut(16, 32, 2)
    z = torch.arange(16*4*4).reshape(1, 16, 4, 4).float()
    actual = shortcut(z)
    assert actual.shape == (1, 32, 2, 2)
    assert torch.equal(actual[:, 8:24], z[:, :, ::2, ::2])
    assert torch.count_nonzero(actual[:, :8]) == 0
    assert torch.count_nonzero(actual[:, 24:]) == 0
