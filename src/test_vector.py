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

def test_cross_product_of_3d_vectors():
    assert Vec3d(1, 0, 0) @ Vec3d(0, 1, 0) == Vec3d(0, 0, 1)

def test_absolute_value_of_3d_vectors():
    assert abs(vector1) == (1.85**2 + 2**2 + 3**2)**0.5

def test_scalar_multiple_of_3d_vectors():
    assert 2 * vector1 == Vec3d(3.7, 4, 6)
    assert 2 * vector1 == vector1 * 2

def test_normalisation_of_3d_vectors():
    assert Vec3d(1, 1, 0).normalise() == Vec3d(2**(-0.5), 2**(-0.5), 0)

def test_floating_point_errors_for_3d_vectors():
    assert Vec3d(0.2, 0.1, 0) + Vec3d(0.1, 0.2, 0) == Vec3d(0.3, 0.3, 0) # in case of floating point errors

# Vec2d TESTS:
# ------------
vec1 = Vec2d(1, 2)
vec2 = Vec2d(3, 4)

def test_addition_of_2d_vectors():
    assert vec1 + vec2 == Vec2d(4, 6)

def test_subtraction_of_2d_vectors():
    assert vec1 - vec2 == Vec2d(-2, -2)

def test_dot_product_of_2d_vectors():
    assert vec1 * vec2 == 11
    assert Vec2d(1, 0) * Vec2d(0, 1) == 0

def test_absolute_value_of_2d_vectors():
    assert abs(vec1) == 5**0.5

def test_scalar_multiple_of_2d_vectors():
    assert 2.5 * vec1 == Vec2d(2.5, 5)
    assert 2 * vec1 == vec1 * 2

def test_floating_point_errors_for_2d_vectors():
    assert Vec2d(0.2, 0) + Vec2d(0.1, 0) == Vec2d(0.3, 0) # in case of floating point errors



# Basis3 / Basis2 TESTS:
# ----------------------
basis_3d_good = Basis3(Vec3d(3, 1, 2), Vec3d(2, 3, 0), Vec3d(1, 0, 1))
basis_3d_bad = Basis3(Vec3d(1, 0, 0), Vec3d(0, 1, 0), Vec3d(2, 3, 0))

def test_isbasis_3d_bad():
    assert basis_3d_bad.isbasis() == False

def test_isbasis_3d_good():
    assert basis_3d_good.isbasis() == True

basis_2d_good = Basis2(Vec2d(0, 1), Vec2d(1, 0))
basis_2d_bad = Basis2(Vec2d(2, 4), Vec2d(1, 2))

def test_isbasis_2d_bad():
    assert basis_2d_bad.isbasis() == False

def test_isbasis_2d_good():
    assert basis_2d_good.isbasis() == True

# coordinate vectors
def test_coordinate_vectors_in_bases():
    assert Vec3d(8, -5, 10).coordinate_vector_in_base(basis_3d_good) == Vec3d(4.0, -3.0, 2.0)

# General Vector Operations TESTS:
# --------------------------------
simple_vec1 = Vec3d(4, 4, 0)
simple_vec2 = Vec3d(1, 0, 0)

def test_projection_and_rejection_of_vectors():
    assert proj(simple_vec1, simple_vec2) == Vec3d(4, 0, 0)
    assert reject(simple_vec1, simple_vec2) == Vec3d(0,4,0)

def test_angle_between_vectors():
    assert abs(angle(Vec2d(0, 1), Vec2d(1, 1)) - math.pi / 4) < 1e-15

def test_isperp_function_bad():
    assert isperp(simple_vec2, simple_vec1) == False

def test_isperp_function_good():
    assert isperp(Vec2d(0, 1), Vec2d(1, 0)) == True

# ORTHOGONAL BASES TEST:
f_vector = Vec3d(1, 3, 4)
orthog_basis = orthogonal_basis_from_forward_vector(f_vector)

def test_perpendicularity_of_vectors_in_orthogonal_basis():
    assert orthog_basis.v1 * orthog_basis.v2 == 0
    assert orthog_basis.v2 * orthog_basis.v3 == 0
    assert orthog_basis.v3 * orthog_basis.v1 == 0

def test_length_of_vectors_in_orthogonal_basis():
    assert abs(abs(orthog_basis.v1) - 1) < 1e-6
    assert abs(abs(orthog_basis.v2) - 1) < 1e-6
    assert abs(abs(orthog_basis.v3) - 1) < 1e-6

def test_direction_of_given_forward_vector():
    assert f_vector.normalise() == orthog_basis.v3


test_addition_of_3d_vectors()
test_subtraction_of_3d_vectors()
test_dot_product_of_3d_vectors()
test_cross_product_of_3d_vectors()
test_absolute_value_of_3d_vectors()
test_scalar_multiple_of_3d_vectors()
test_normalisation_of_3d_vectors()
test_floating_point_errors_for_3d_vectors()

test_addition_of_2d_vectors()
test_subtraction_of_2d_vectors()
test_dot_product_of_2d_vectors()
test_absolute_value_of_2d_vectors()
test_scalar_multiple_of_2d_vectors()
test_floating_point_errors_for_2d_vectors()

test_isbasis_3d_bad()
test_isbasis_3d_good()

test_isbasis_2d_bad()
test_isbasis_2d_good()

test_coordinate_vectors_in_bases()
test_projection_and_rejection_of_vectors()
test_angle_between_vectors()
test_isperp_function_bad()
test_isperp_function_good()
test_perpendicularity_of_vectors_in_orthogonal_basis()
test_length_of_vectors_in_orthogonal_basis()
test_direction_of_given_forward_vector()

print("All tests passed.")