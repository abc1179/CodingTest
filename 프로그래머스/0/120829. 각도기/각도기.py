def solution(angle):
    if angle == 0 or angle == 180:
        return 4
    elif angle < 90:
        return 1
    elif angle > 90:
        return 3
    else:
        return 2