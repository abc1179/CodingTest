def solution(num_list):
    a = sum(1 for i in num_list if i%2==0)
    return [a, len(num_list)-a]