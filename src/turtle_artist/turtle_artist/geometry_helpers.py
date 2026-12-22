import math


def get_shape_geometry(shape):

    if shape == 'square':
        return 4, math.pi / 2

    elif shape == 'triangle':
        return 3, 2 * math.pi / 3

    else:
        raise ValueError('Invalid shape name')