import math
import numpy as np
import matplotlib.pyplot as plt

EQUALITY_ERROR = 7

def set_equality_error(n):
    """
    Sets the new number of decimals to which components of vectors are checked for equality.

    Parameters
    ----------
    n : (positive) integer
    """
    if isinstance(n, int) and n > 0:
        global EQUALITY_ERROR
        EQUALITY_ERROR = n
    else:
        raise "Equality error must be a positive integer!"

class Vec3d:
    """
    This class handles how all 3-Dimensional vectors interact with
    each other and themselves, such as subtraction, normalisation etc.
    """
    def __init__(self, x, y, z):
        """
       Creates a Vec3d object by assigning it's scalar components to the other parameters
       passed into the function.

       Parameters
       ----------
       self : Vec3d
           The value of the Vec3d object passed into the function.
       x : float
           The variable representing the first scalar component in the Vec3d object "self".
       y : float
           The variable representing the second scalar component in the Vec3d object "self".
       z : float
           The variable representing the third scalar component in the Vec3d object "self".
       """
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        """
        Calculates and returns the addition of two Vec3d objects.

        Parameters
        ----------
        self : Vec3d
            The value of the first Vec3d object.
        other : Vec3d
            The value of the second Vec3d object.

        Returns
        -------
        Vec3d
            The new Vec3d object made from (self + other).
        """
        return Vec3d(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        """
        Calculates and returns the subtraction of two Vec3d objects.

        Parameters
        ----------
        self : Vec3d
            The value of the first Vec3d object.
        other : Vec3d
            The value of the second Vec3d object.

        Returns
        -------
        Vec3d
            The new Vec3d object made from (self - other).
        """
        return Vec3d(self.x - other.x, self.y - other.y, self.z - other.z)

    def __neg__(self):
        """
        Calculates and returns the negation of a Vec3d object.

        Parameters
        ----------
        self : Vec3d
            The value of the Vec3d object passed into the function.

        Returns
        -------
        Vec3d
            The new Vec3d object made from -(self).
        """
        return Vec3d(-self.x, -self.y, -self.z)

    def __abs__(self):
        """
        Calculates and returns the magnitude of a Vec3d object.

        Parameters
        ----------
        self : Vec3d
            The value of the Vec3d object passed into the function.

        Returns
        -------
        Vec3d
            The new Vec3d object made from |self|.
        """
        return (self.x * self.x + self.y * self.y + self.z * self.z) ** 0.5

    def __matmul__(self, other): #cross product 23 31 12
        """
        Calculates and returns the cross product of two Vec3d objects.

        Parameters
        ----------
        self : Vec3d
            The value of the first Vec3d object.
        other : Vec3d
            The value of the second Vec3d object.

        Returns
        -------
        Vec3d
            The new Vec3d object made from (self x other).
        """
        return Vec3d(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x,
            )

    def __mul__(self, other): #dot product & scalar product
        """
        Calculates and returns the dot product multiplication of two Vec3d objects
        if and only if "other" is a Vec3d object. If "other" is a float, it returns
        the scalar multiplication of "self" and "other".

        Parameters
        ----------
        self : Vec3d
            The value of the first Vec3d object.
        other : Vec3d
            The value of the second Vec3d object.

        Returns
        -------
        Vec3d
            The new Vec3d object made from either (self ⋅ other) or (self * other).
        """
        if isinstance(other, Vec3d):
            return self.x * other.x + self.y * other.y + self.z * other.z
        if isinstance(other, (int, float)):
            return Vec3d(self.x * other, self.y * other, self.z * other)
        return NotImplemented

    def __rmul__(self, other): #scalar product
        """
        Calculates and returns the scalar product multiplication between a float
        and a Vec3d object.

        Parameters
        ----------
        self : Vec3d
            The value of the first Vec3d object.
        other : float
            A rational number that is multiplying

        Returns
        -------
        Vec3d
            The new Vec3d object made from (self * other).
        """
        if isinstance(other, (int, float)):
            return Vec3d(other * self.x, other * self.y, other * self.z)
        return NotImplemented

    def __eq__(self, other):
        """
        Checks if two vectors are equal up to a number of decimal places given by the EQUALITY_ERROR (default 7)

        Parameters:
        -----------
        Self: Vec3d
        Other: Vec3d

        Returns
        -------
        Boolean:
        True if the 2 vectors are equal to EQUALITY_ERROR number of decimal places.
        """
        return (round(self.x, EQUALITY_ERROR) == round(other.x, EQUALITY_ERROR)
                and round(self.y, EQUALITY_ERROR) == round(other.y, EQUALITY_ERROR)
                and round(self.z, EQUALITY_ERROR) == round(other.z, EQUALITY_ERROR))

    def __repr__(self):
        """
        Defines the string representation of a Vec3d object.

        Parameters
        ----------
        self : Vec3d
            The value of the Vec3d object passed into the function.

        Returns
        -------
        string
            The Vec3d object in the form "Vec3d(x, y, z)"
        """
        return f"Vec3d({round(self.x, 6)}, {round(self.y, 6)}, {round(self.z, 6)})"

    def __str__(self):
        """
        Defines the string representation of a Vec3d object.

        Parameters
        ----------
        self : Vec3d
            The value of the Vec3d object passed into the function.

        Returns
        -------
        string
            The Vec3d object in the form "Vec3d(x, y, z)"
        """
        return f"Vec3d({round(self.x, 6)}, {round(self.y, 6)}, {round(self.z, 6)})"

    def normalise(self):
        """
        Normalises a vector "self" by scaling it to have a magnitude of 1
        while keeping its direction the same.

        Parameters
        ----------
        self : Vec3d
            The value of the Vec3d object passed into the function.

        Returns
        -------
        Vec3d
            The new Vec3d object made from the normalisation of "self".
        """
        return self * (1 / abs(self))

    def coordinate_vector_in_base(self, base):
        """
        First it checks if "base" is a Basis3 object and whether it is a valid basis,
        returning a ValueError if not.

        It then creates a 3x3 matrix A (where the columns are the basis vectors) and
        the vector B, and finds the vector x that satisfies A * x = B.

        Finally, it creates and returns a new vector "coord_vec" that contains the
        coordinates in that basis.

        Parameters
        ----------
        self : Vec3d
            The value of the Vec3d object passed into the function.
        base : Basis3
            The value of the Basis3 object passed into the function.

        Returns
        -------
        Vec3d
            The new Vec3d object that contains the coordinates in the basis.
        """
        if not isinstance(base, Basis3):
            return NotImplemented
        if base.isbasis():
            A = np.array([[base.v1.x, base.v2.x, base.v3.x],
                          [base.v1.y, base.v2.y, base.v3.y],
                          [base.v1.z, base.v2.z, base.v3.z]])
            B = np.array([self.x, self.y, self.z])
            x = np.linalg.solve(A, B)
            coord_vec = Vec3d(float(x[0]), float(x[1]), float(x[2]))
            return coord_vec
        else:
            raise ValueError("Basis must be a valid basis")

class Vec2d:
    """
    This class handles how all 2-Dimensional vectors interact with
    each other and themselves, such as subtraction, normalisation etc.
    """
    def __init__(self, x, y):
        """
        Creates a Vec2d object by assigning it's scalar components to the other parameters
        passed into the function.

        Parameters
        ----------
        self : Vec3d
            The value of the Vec3d object passed into the function.
        x : float
            The variable representing the first scalar component in the Vec3d object "self".
        y : float
            The variable representing the second scalar component in the Vec3d object "self".
        """
        self.x = x
        self.y = y

    def __add__(self, other):
        """
        Calculates and returns the addition of two Vec2d objects.

        Parameters
        ----------
        self : Vec2d
            The value of the first Vec2d object.
        other : Vec2d
            The value of the second Vec2d object.

        Returns
        -------
        Vec2d
            The new Vec2d object made from (self + other).
        """
        return Vec2d(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """
        Calculates and returns the subtraction of two Vec2d objects.

        Parameters
        ----------
        self : Vec2d
            The value of the first Vec2d object.
        other : Vec2d
            The value of the second Vec2d object.

        Returns
        -------
        Vec2d
            The new Vec2d object made from (self - other).
        """
        return Vec2d(self.x - other.x, self.y - other.y)

    def __neg__(self):
        """
        Calculates and returns the negation of a Vec2d object.

        Parameters
        ----------
        self : Vec2d
            The value of the Vec2d object passed into the function.

        Returns
        -------
        Vec2d
            The new Vec2d object made from -(self).
        """
        return Vec2d(-self.x, -self.y)

    def __abs__(self):
        """
        Calculates and returns the magnitude of a Vec2d object.

        Parameters
        ----------
        self : Vec2d
            The value of the Vec3d object passed into the function.

        Returns
        -------
        Vec2d
            The new Vec3d object made from |self|.
        """
        return (self.x * self.x + self.y * self.y) ** 0.5

    def __mul__(self, other): #dot product & scalar product
        """
        Calculates and returns the dot product multiplication of two Vec2d objects
        if and only if "other" is a Vec2d object. If "other" is a float, it returns
        the scalar multiplication of "self" and "other".

        Parameters
        ----------
        self : Vec2d
            The value of the first Vec2d object.
        other : Vec2d
            The value of the second Vec2d object.

        Returns
        -------
        Vec2d
            The new Vec2d object made from either (self ⋅ other) or (self * other).
        """
        if isinstance(other, Vec2d):
            return self.x * other.x + self.y * other.y
        if isinstance(other, (int, float)):
            return Vec2d(self.x * other, self.y * other)
        return NotImplemented

    def __rmul__(self, other): #scalar product
        """
        Calculates and returns the scalar product multiplication between a float
        and a Vec2d object.

        Parameters
        ----------
        self : Vec2d
            The value of the first Vec2d object.
        other : float
            A rational number that is multiplying

        Returns
        -------
        Vec2d
            The new Vec3d object made from (self * other).
        """
        if isinstance(other, (int, float)):
            return Vec2d(other * self.x, other * self.y)
        return NotImplemented

    def __eq__(self, other):
        """
        Checks if two vectors are equal up to a number of decimal places given by the EQUALITY_ERROR (default 7)

        Parameters:
        -----------
        Self: Vec2d
        Other: Vec2d

        Returns
        -------
        Boolean:
        True if the 2 vectors are equal to EQUALITY_ERROR number of decimal places.
        """
        return (round(self.x, EQUALITY_ERROR) == round(other.x, EQUALITY_ERROR)
                and round(self.y, EQUALITY_ERROR) == round(other.y, EQUALITY_ERROR))

    def __repr__(self):
        """
        Defines the string representation of a Vec2d object.

        Parameters
        ----------
        self : Vec2d
            The value of the Vec2d object passed into the function.

        Returns
        -------
        string
            The Vec2d object in the form "Vec2d(x, y)"
        """
        return f"Vec2d({self.x}, {self.y})"

    def __str__(self):
        """
        Defines the string representation of a Vec2d object.

        Parameters
        ----------
        self : Vec2d
            The value of the Vec2d object passed into the function.

        Returns
        -------
        string
            The Vec2d object in the form "Vec2d(x, y)"
        """
        return f"Vec2d({self.x}, {self.y})"

    def normalise(self):
        """
        Normalises a vector "self" by scaling it to have a magnitude of 1
        while keeping its direction the same.

        Parameters
        ----------
        self : Vec2d
            The value of the Vec2d object passed into the function.

        Returns
        -------
        Vec2d
            The new Vec2d object made from the normalisation of "self".
        """
        return self * (1 / abs(self))

    def coordinate_vector_in_base(self, base):
        """
        First it checks if "base" is a Basis2 object and whether it is a valid basis,
        returning a ValueError if not.

        It then creates a 2x2 matrix A (where the columns are the basis vectors) and
        the vector B, and finds the vector x that satisfies A * x = B.

        Finally, it creates and returns a new vector "coord_vec" that contains the
        coordinates in that basis.

        Parameters
        ----------
        self : Vec2d
            The value of the Vec3d object passed into the function.
        base : Basis2
            The value of the Basis3 object passed into the function.

        Returns
        -------
        Vec2d
            The new Vec3d object that contains the coordinates in the basis.
        """
        if not isinstance(base, Basis2):
            return NotImplemented
        if base.isbasis():
            A = np.array([[base.v1.x, base.v2.x],
                          [base.v1.y, base.v2.y]])
            B = np.array([self.x, self.y])
            x = np.linalg.solve(A, B)
            coord_vec = Vec2d(float(x[0]), float(x[1]))
            return coord_vec
        else:
            raise ValueError("Basis must be a valid basis")

class Basis3:
    def __init__(self, v1, v2, v3):
        """
        Simulates a set of 3 defined (Vec3d) vectors in a vector space.

        Parameters
        ----------
        Self: Basis3
           The set of the 3 vectors
        v1: The first vector in the bases
        v2: The second vector in the bases
        v3: The third vector in the bases
        """
        if not all(isinstance(v, Vec3d) for v in (v1, v2, v3)):
            raise TypeError("Basis3 requires Vec3d objects.")

        self.v1 = v1
        self.v2 = v2
        self.v3 = v3

    def __repr__(self):
        """
        Defines the string representation of the basis.

        Parameters
        ----------
        Self: Basis3

        Returns
        -------
        String
            The basis object in the form "{ (v1, v2, v3) }"

        """
        return f"{{ {self.v1}, {self.v2}, {self.v3} }}"

    def __eq__(self, other):
        """
        Checks if two bases are equal by checking if each vector in each basis are equal to
        EQUALITY_ERROR (default 7) number of decimal places.
        i.e using the Vec3d __eq__ function

        Parameters:
        -----------
        Self: Basis3d
        Other: Basis3d

        Returns:
        -------
        Boolean:
        True if both Bases are equal.
        """
        return self.v1 == other.v1 and self.v2 == other.v2 and self.v3 == other.v3

    def isbasis(self):
        """
        Determines whether Basis3 is a basis, i.e. linearly independent
        and a spanning set for R^3

        Parameters
        ----------
        Self: Basis3

        Returns
        -------
        Boolean:
        True if Basis3 is a basis and False if Basis3 is not a basis.
        """
        return self.v1 * (self.v2 @ self.v3) != 0

class Basis2:
    def __init__(self, v1, v2):
        """
        Simulates a set of 2 defined (Vec2d) vectors in a vector space.

        Parameters
        ----------
        Self: Basis2
           The set of the 2 vectors
        v1: The first vector in the bases
        v2: The second vector in the bases
        """
        if not all(isinstance(v, Vec2d) for v in (v1, v2)):
            raise TypeError("Basis2 requires Vec2d objects.")
        self.v1 = v1
        self.v2 = v2

    def __repr__(self):
        """
        Defines the string representation of a 2D Basis.

        Parameters
        ----------
        Self: Basis2

        Returns
        -------
        String
          Basis in the form "{ v1, v2 }"
        """
        return f"{{ {self.v1}, {self.v2} }}"

    def __eq__(self, other):
        """
        Checks if two bases are equal by checking if each vector in each basis are equal to
        EQUALITY_ERROR (default 7) number of decimal places.
        i.e using the Vec3d __eq__ function

        Parameters:
        -----------
        Self: Basis2d
        Other: Basis2d

        Returns:
        -------
        Boolean:
        True if both Bases are equal.
        """
        return self.v1 == other.v1 and self.v2 == other.v2

    def isbasis(self):
        """
        Checks whether Basis2 is a basis, ie, linearly independent
        and a spanning set for R^2.

        Parameters
        ----------
        Self: Basis2

        Returns
        -------
        Boolean:
        True if Basis2 is a basis and False if Basis2 is not a basis
        """
        return self.v1.x * self.v2.y != self.v2.x * self.v1.y

def proj(a, b):
    """
    Projects vector, a, on to another defined vector, b, such that
    it is parallel with it.

    Parameters
    ----------
    a: Vec2D, Vec3D
      The value of the Vec2/3D being passed into the funtion.
    b: Vec2D, Vec3D
      The other value of the Vec2/3D being passed into the funtion.

    Returns:
    --------
    Vec3d: The projection of vector a onto vector b.
    Takes the form "Vec3D(A, B, C)" where A, B and C are Real numbers.
    """
    return b * ((a * b) / (b * b))   # proj of a onto b

def reject(a, b):
    """
    Gives the vector rejection of a from b -
    the orthogonal projection of a onto the orthogonal plane
    of vector b.

    Parameters:
    ----------
     a: Vec2D, Vec3D
      The value of the Vec2/3D being passed into the funtion.
    b: Vec2D, Vec3D
      The other value of the Vec2/3D being passed into the funtion.

    Returns:
    --------
    Vec3d: The rejection of a from b
    Takes the form "Vec3D(A, B, C)" where A, B and C are Real numbers.
    """
    return a - proj(a, b)

def angle(a, b):
    """
    Calculates the smaller of the 2 angles given between vector a and b.

    Parameters:
    ----------
    a: Vec3d
    b: Vec3d

    Returns:
    --------
    Float:
    Angle between vectors a and b in radians
    """
    return math.acos((a * b) / (abs(a) * abs(b)))

def isperp(v1, v2):
    """
    Checks if two 3D or two 3D vectors v1 and v2 are perpendicular by checking
    if their dot product is equal to zero (at which point they are perpendicular).

    Parameters
    ---------
    v1: Vec3d/Vec2d
        The value of the first vector (either 3D or 2D)
    v2: Vec3d/Vec2d
        The value of the first vector (either 3D or 2D)

    Returns
    ------
    Boolean
        The True or False value of whether the dot product of the two vectors are equal to zero.
    """
    if isinstance(v1, Vec3d) and isinstance(v2, Vec3d) or isinstance(v1, Vec2d) and isinstance(v2, Vec2d):
        return v1 * v2 == 0
    else:
        raise TypeError("Needs two Vec3d / Vec2d objects")

colors = ["royalblue", "darkgreen", "orange",
          "purple", "black", "teal"]

def display(list_of_vectors):
    """
    Displays a visual representation of a list of vectors parsed into the function, using matplotlib.
    All vectors begin at the origin.

    Parameters:
    -----------
    array: list_of_vectors
        A list of Vec3d or Vec2d objects
    """
    if all(isinstance(v, Vec3d) for v in list_of_vectors):
        fig = plt.figure(figsize=(7, 7), dpi=120)
        ax = fig.add_subplot(111, projection='3d')
        maxVal = 0
        for i, vec in enumerate(list_of_vectors):
            ax.quiver(0, 0, 0, vec.x, vec.y, vec.z, color=colors[i % len(colors)])
            maxComponent = max(abs(vec.x), abs(vec.y), abs(vec.z))
            if maxComponent > maxVal:
                maxVal = maxComponent
        ax.set_xlim([-maxVal, maxVal])
        ax.set_ylim([-maxVal, maxVal])
        ax.set_zlim([-maxVal, maxVal])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.set_box_aspect([1, 1, 1])
        ax.xaxis.pane.fill = False
        ax.yaxis.pane.fill = False
        ax.zaxis.pane.fill = False
        ax.view_init(elev=20, azim=40)
        plt.tight_layout()
        plt.show()
    elif all(isinstance(v, Vec2d) for v in list_of_vectors):
        fig = plt.figure(figsize=(7,7), dpi=120)
        ax = fig.subplots()
        maxVal = 1
        for i, vec in enumerate(list_of_vectors):
            ax.quiver(
                0, 0,
                vec.x, vec.y,
                color=colors[i % len(colors)],
                angles='xy',
                scale_units='xy',
                scale=1
            )
            maxComponent = max(abs(vec.x), abs(vec.y))
            if maxComponent > maxVal:
                maxVal = maxComponent
        ax.set_xlim([-maxVal, maxVal])
        ax.set_ylim([-maxVal, maxVal])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        plt.tight_layout()
        plt.show()

def orthogonal_basis_from_forward_vector(f):
    """
    Creates a Basis3 object such that each vector within the Basis3 is a unit vector, and the given forward
    vector f acts as the new Z-axis direction. The other vectors act as X and Y axes, and all vectors are at right
    angles to each other.

    Parameters:
    ----------
    Vec3d: f
        The forward vector defining the direction of the new Z-axis

    Return:
    -------
    Basis3
        The orthogonal basis such that the normalisation of f is the new Z axis.
    """
    # returns a basis of unit vectors such that the given vector is the forward vector f in the form (right, up, forward)
    if f.normalise() == Vec3d(0, 0, 1) or f.normalise() == Vec3d(0, 0, -1):
        world_up = Vec3d(0, 1, 0)
    else:
        world_up = Vec3d(0, 0, 1)
    r = (f @ world_up).normalise()
    u = (r @ f).normalise()
    return Basis3(r, u, f.normalise())