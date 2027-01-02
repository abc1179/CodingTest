def solution(dot):
    if dot[0] < 0:
        return 3 if dot[1] < 0 else 2
    else:
        return 4 if dot[1] < 0 else 1