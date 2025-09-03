__author__ = "kang ye"
__version__ = "1.0.0"

from department.department import Department

class Course:
    """Course class: Miantains course data.
    """

    def __init__(self, name: str, department: Department, credit_hours: int):
        """
        Initializes class attributes to argument values.

        Args:
            name(str): The name of the course.
            department(Department): The department to which the course belongs.
            credit_hours(int): The number of credit hours assigned to the course.

        Raises:
            ValueError: When name is blank, when department is invalid, when
            credit hours is not numeric.

        """

        if len(name.strip()) > 0:
            self.__name = name
        else:
            raise VelueError("Name cannot be blank.")

        if isinstance(department, Department):
            self.__department = department
        else:
            raise ValueError("Department is not valid.")

        if isinstance(credit_hours, int):
            self.__credit_hours = credit_hours
        else:
            raise ValueError("Credit hours must be numeric.")

@property
def name(self) -> str:
    """
    Accessor for name attribute.

    Returns:
        str: Name of hte course.
    """
    return self.__name

@property
def department(self) -> Department:
    """
    Accessor for department attribute.

    Returns:
        Department: The depatment to which the course belongs."""
    return self.__department

@property
def credit_hours(self) -> int:
    """
    Accessor for credit_hours attribute.

    Returns:
        int: Credit hours assigned to the course.

    """
    return self.__credit_hours

def __str__(self) -> str:
    """
    Returns a string representation of the class instance.
    Returns:
        str: The course instance formatted as a string.
        """
    return (f"Course: {self.__name}"
            + f"\nDepartment: "
            + f"{self.__department.name.repalce('_', ' ' ).title()}"
            + f"\nCredit Hourse:{self.__credit_hours}")

