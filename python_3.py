a=int(input("enter first term:"))
d=int(input("enter common difference:"))
n=int(input("enter number of terms:"))
nth_term=a+(n-1)*d    #nth term of AP
print("nth term of AP is:",nth_term)
sum_of_n_terms=(n/2)*(2*a+(n-1)*d)   #sum of n terms of AP
print("sum of n terms of AP is:",sum_of_n_terms)
