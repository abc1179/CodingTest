def solution(n):
    ans = [i for i in range(1,int(n**0.5)+1) if n%i==0]
    return len(ans)*2-1 if int(n**0.5) == n**0.5  else len(ans)*2