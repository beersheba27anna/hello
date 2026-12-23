from random import randint
N_POINTS = 100_000_000_000
MIN_BRAKING_POINT = 1
MAX_BRAKING_POINT = N_POINTS

__breaking_point = randint(MIN_BRAKING_POINT, MAX_BRAKING_POINT)
def access_point(point: int)->None:
    if point >= __breaking_point:
        raise ValueError("point is out of access")

def get_breaking_point()->int:
    """
    returns breaking point value only using the above access_point function
    """ 
    left, right = MIN_BRAKING_POINT, MAX_BRAKING_POINT
    while left < right:
        mid = (left + right) // 2
        try:
            access_point(mid)
            left = mid + 1
        except ValueError:
            right = mid
    return right
