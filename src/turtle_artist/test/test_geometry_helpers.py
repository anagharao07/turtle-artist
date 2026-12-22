import math

from turtle_artist.geometry_helpers import get_shape_geometry


def test_square_geometry():
    sides, angle = get_shape_geometry('square')

    assert sides == 4
    assert math.isclose(angle, math.pi / 2)


def test_triangle_geometry():
    sides, angle = get_shape_geometry('triangle')

    assert sides == 3
    assert math.isclose(angle, 2 * math.pi / 3)