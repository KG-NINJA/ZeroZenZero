import pytest

from analyze_ndvi import ndvi


@pytest.mark.parametrize(
    "red,nir,expected",
    [(0.2, 0.6, 0.5), (0.6, 0.2, -0.5), (0.1, 0.1, 0), (0, 1, 1), (1, 0, -1)],
)
def test_normalized_difference(red, nir, expected):
    assert ndvi(red, nir) == pytest.approx(expected)


def test_no_signal_is_not_zero_index():
    assert ndvi(0, 0) is None


@pytest.mark.parametrize("bad", [-0.1, 1.01, float("nan"), float("inf")])
def test_out_of_range(bad):
    with pytest.raises(ValueError):
        ndvi(bad, 0.5)
    with pytest.raises(ValueError):
        ndvi(0.5, bad)
