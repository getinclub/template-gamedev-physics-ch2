from collision import circle_circle_overlap


def test_touching_circles():
    assert circle_circle_overlap(0, 0, 1, 2, 0, 1)
