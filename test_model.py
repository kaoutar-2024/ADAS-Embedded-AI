from model import synthetic, bright_fraction
def test_fraction():
    assert abs(bright_fraction(synthetic()) - .09) < 1e-9
