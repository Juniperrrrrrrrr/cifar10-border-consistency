import numpy as np

def shift(x, dx, dy, mode):
    h, w = x.shape[:2]
    padded = np.pad(x, ((4, 4), (4, 4), (0, 0)), mode=mode)
    return padded[4-dy:4-dy+h, 4-dx:4-dx+w]

x = np.random.default_rng(2026).random((32, 32, 3))
yy, xx = np.indices((32, 32))
for dx in range(-4, 5):
    for dy in range(-4, 5):
        valid = ((xx-dx >= 0) & (xx-dx < 32) &
                 (yy-dy >= 0) & (yy-dy < 32))
        assert valid.sum() == (32-abs(dx)) * (32-abs(dy))
        for mode in ("constant", "reflect", "edge"):
            out = shift(x, dx, dy, mode)
            assert out.shape == x.shape
            np.testing.assert_array_equal(
                out[valid], x[yy[valid]-dy, xx[valid]-dx])
            if mode == "constant":
                assert np.all(out[~valid] == 0)
r = shift(x, 2, 0, "reflect")
e = shift(x, 2, 0, "edge")
np.testing.assert_array_equal(r[:, :2], x[:, [2, 1]])
np.testing.assert_array_equal(e[:, :2], x[:, [0, 0]])
y = np.array([0, 1, 2, 3])
b = np.array([0, 1, 1, 1])
r = np.array([0, 2, 2, 1])
assert np.mean(b != r) == 0.5
assert np.mean((b == y) & (r == y)) == 0.25
assert np.mean((b == r) & (b != y)) == 0.25
print("Reference checks passed.")
