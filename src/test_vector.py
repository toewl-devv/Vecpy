from vecpy import *

# Vec3d TESTS:
# ------------
vector1 = Vec3d(1.85, 2, 3)
vector2 = Vec3d(-1, 0, 4.2)

def test_addition_of_3d_vectors():
    assert vector1 + vector2 == Vec3d(0.85, 2, 7.2)

def test_subtraction_of_3d_vectors():
    assert vector1 - vector2 == Vec3d(2.85, 2, -1.2)

def test_dot_product_of_3d_vectors():
    assert vector1 * vector2 == -1.85 + 0 + 3*4.2
    assert Vec3d(1, 0, 0) * Vec3d(0, 1, 0) == 0

assert Vec3d(1, 0, 0) @ Vec3d(0, 1, 0) == Vec3d(0, 0, 1)
assert abs(vector1) == (1.85**2 + 2**2 + 3**2)**0.5
assert 2 * vector1 == Vec3d(3.7, 4, 6)
assert 2 * vector1 == vector1 * 2
assert Vec3d(1, 1, 0).normalise() == Vec3d(2**(-0.5), 2**(-0.5), 0)

# Vec2d TESTS:
# ------------
vec1 = Vec2d(1, 2)
vec2 = Vec2d(3, 4)

assert vec1 + vec2 == Vec2d(4, 6)
assert vec1 - vec2 == Vec2d(-2, -2)
assert vec1 * vec2 == 11
assert Vec2d(1, 0) * Vec2d(0, 1) == 0
assert abs(vec1) == 5**0.5
assert 2.5 * vec1 == Vec2d(2.5, 5)
assert Vec2d(0.2, 0) + Vec2d(0.1, 0) == Vec2d(0.3, 0) # in case of floating point errors

# Basis3 / Basis2 TESTS:
# ----------------------
basis_3d_good = Basis3(Vec3d(3, 1, 2), Vec3d(2, 3, 0), Vec3d(1, 0, 1))
basis_3d_bad = Basis3(Vec3d(1, 0, 0), Vec3d(0, 1, 0), Vec3d(2, 3, 0))

assert basis_3d_bad.isbasis() == False
assert basis_3d_good.isbasis() == True

basis_2d_good = Basis2(Vec2d(0, 1), Vec2d(1, 0))
basis_2d_bad = Basis2(Vec2d(2, 4), Vec2d(1, 2))

assert basis_3d_bad.isbasis() == False
assert basis_3d_good.isbasis() == True

# coordinate vectors
assert Vec3d(8, -5, 10).coordinate_vector_in_base(basis_3d_good) == Vec3d(4.0, -3.0, 2.0)

# General Vector Operations TESTS:
# --------------------------------
simple_vec1 = Vec3d(4, 4, 0)
simple_vec2 = Vec3d(1, 0, 0)

assert proj(simple_vec1, simple_vec2) == Vec3d(4, 0, 0)
assert reject(simple_vec1, simple_vec2) == Vec3d(0,4,0)
assert abs(angle(Vec2d(0, 1), Vec2d(1, 1)) - math.pi / 4) < 1e-15
assert isperp(simple_vec2, simple_vec1) == False
assert isperp(Vec2d(0, 1), Vec2d(1, 0)) == True

# ORTHOGONAL BASES TEST:
f_vector = Vec3d(1, 3, 4)
orthog_basis = orthogonal_basis_from_forward_vector(f_vector)

assert orthog_basis.v1 * orthog_basis.v2 == 0
assert orthog_basis.v2 * orthog_basis.v3 == 0
assert orthog_basis.v3 * orthog_basis.v1 == 0

assert abs(abs(orthog_basis.v1) - 1) < 1e-6
assert abs(abs(orthog_basis.v2) - 1) < 1e-6
assert abs(abs(orthog_basis.v3) - 1) < 1e-6

assert f_vector.normalise() == orthog_basis.v3

print("All tests passed.")
