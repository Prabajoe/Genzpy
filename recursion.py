def find_sum(n):

     if n==10:
       return n
   
     return n * find_sum(n+1)

print(find_sum(1))