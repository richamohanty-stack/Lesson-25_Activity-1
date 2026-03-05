nums1=[1,2,3]
nums2=[3,4,5]

result=map(lambda x,y: x+y,nums1,nums2)

print("The sum of the two lists is: ", list(result))


nums=[1,2,3,4,5,6,7,8,9,10]
def square(n):
    return n*n

sq=list(map(square, nums))

print("The squares of the numbers are: ", sq)