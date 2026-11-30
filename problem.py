# # fizzbuzz problem
# class Solution:
#     def fizzBuzz(self, n: int) -> List[str]:
#         result = []
#         for i in range(1, n + 1):
#             if i % 15 == 0:
#                 result.append("FizzBuzz")
#             elif i % 3 == 0:
#                 result.append("Fizz")
#             elif i % 5 == 0:
#                 result.append("Buzz")
#             else:
#                 result.append(str(i))
#         return result
    
# # count odd Number in an interval range
# class Solution:
#     def countOdds(self, low: int, high: int) -> int:
#        return (high+1)//2 - low//2
   
   
# # how many numbers are smaller than the current number
# class Solution:
#     def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
#         result = [] 
#         for i in nums:
#             c = 0
#             for j in nums:
#                 if j < i:
#                     c += 1
#             result.append(c)
#         return result
    
    
# #  Count the Digits With Even Number of Digits
# class Solution:
#     def findNumbers(self, nums: list[int]) -> int:
#         count = 0
#         for num in nums:
        
        
        

    
# # subtract the product and sum of digits of an integer
# class Solution:
#     def subtractProductAndSum(self, n: int) -> int:
#         temp = n
#         sum = 0
#         product = 1
#         while temp>0:
#             r = temp % 10
#             product *= r
#             sum += r
#             temp //= 10
            
#         return product - sum



# Palindrome Number
# class Solution:
#     def isPalindrome(self, x: int) -> bool:
#         if x < 0:
        #     return False

        # original = x
        # reverse = 0

        # while x > 0: 
        #     digit = x % 10 
        #     reverse = reverse * 10 + digit
        #     x = x // 10

        # return original == reverse  


# Kids with the Greatest Number of Conkies
# class Solution:
#     def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
#         max_candies = max(candies)
#         result = []
#         for candy in candies:
#             if (candy+extraCandies) >= max_candies:
#                 result.append(True)
#             else:
#                 result.append(False)
#         return result

# Recursion
# Power of Two
# class Solution:
#     def isPowerOfTwo(self, n: int) -> bool:
#         # while n%2==0:
#         #     n//2
#         # return n==1
        
# base case of recursive 
        # if n<=0:
        #     return False
        # if n==1:
        #     return True
        # if n%2!=0:
        #     return False
        # # recursive case 
        # return self.isPowerOfTwo(n//2)
    
    
# Power of Three
# class Solution: 
#     def isPowerofThree(self, n: int) -> bool:
#         if n<=0:
#             return False
#         if n==1:
#             return True
#         if n%3!=0:
#             return False
#         return self.isPowerofThree(n//3)
    
# # Power of four
# class Solution:
#      def isPowerofFour(self, n: int) -> bool:
#        if n<=0:
#           return False
#        if n==1:
#          return True
#        if n%4!=0:
#          return False
#        return self.isPowerofFour(n//4)

# # pow(x,n) 
# class Solution:
#   def findPow(self, x: float, n: int) -> float:
#     #   base case
#     if n==0:
#         return 1
#     # recursive case
#     a = self.findPow(x, n//2)
#     if n%2==0:
#         return a*a
#     else:
#         return a*a*x 
#   def myPow(self, x: float, n: int) -> float:
#         if n>=0:
#             return self.findPow(x, n)
#         else:
#             return 1/self.findPow(x, n*(-1))
  
# # fibonacci number
# class Solution:
#     def fib(self, n: int) -> int:
#         # base case
#         if n==0:
#             return 0
#         if n==1:
#             return 1
#         # recursive case
#         return self.fib(n-1)+self.fib(n-2) 

# # N-th tribonacci number
# class Solution:
#     def tribonacci(self, n: int) -> int:
#         # base case
#         if n==0:
#             return 0
#         if n==1 or n==2:
#             return 1
#         # recursive case
#         return self.tribonacci(n-1)+self.tribonacci(n-2)+self.tribonacci(n-3)
  
  
# Running Sum of 1d Array  
# class Solution:
#     def runningSum(self, nums: list[int]) -> list[int]:
#         n = len(nums) 
#         ans = []
#         ans.append(nums[0])
#         for i in range(1, n):
#             x = ans[i-1]+nums[i]
#             ans.append(x)
#         return ans    
                   
                   
# # # Remove Duplicates from Sorted Array (day11)
# class Solution:
#     def removeDuplicates(self, nums: list[int]) -> int:
#         n = len(nums)
#         start = 0
#         for i in range(1, n):
#             # unique element found
#             if nums[i] != nums[start]:
#                 start+=1
#                 nums[start] = nums[i]
                
#         return start+1
 
# # Remove Duplicates from Sorted Array II  
# class Solution:
#     def removeDuplicates(self, nums: list[int]) -> int:
#         n = len(nums)
        
#         if n<=2:
#             return n
        
#         start = 1
#         for i in range(2, n):
#             # unique element found
#             if nums[i] != nums[start-1]:
#                 start+=1
#                 nums[start] = nums[i]
                         
#         return start+1
    
# Sort Array By parity
# class Solution: 
#     def sortArrayByParity(self, nums: list[int]) -> list[int]:
#         n = len(nums)
        
#         start = 0
#         for i in range(n):
#             if nums[i]%2==0:
#                 temp = nums[i]
#                 nums[i] = nums[start]
#                 nums[start] = temp
#                 start+=1
#         return nums 
    
#  Sort Array by parity II
# class Solution:
#     def sortArrayByParityII(self, nums: list[int]) -> list[int]:
#         n = len(nums)
#         result = [0]*n
        
#         even = 0
#         odd = 1
        
#         for num in nums:
#             if num % 2 == 0:
#                 result[even] = num
#                 even += 2
#             else:
#                 result[odd] = num
#                 odd += 2
                    
#         return result

# Maximum Subarray (day13)
# class Solution:
#     def maxSubArray(self, nums: list[int]) -> int:
#         curr_sum = 0
#         max_sum = nums[0]
        
#         for i in range(len(nums)):
#             curr_sum += nums[i]
#             if curr_sum > max_sum:
#                 max_sum = curr_sum
#                 if curr_sum < 0:
#                     curr_sum = 0
#         return max_sum      
    
    
# #  Best time to buy and sell stock
# class Solution:
#     def maxProfit(self, prices: list[int]) -> int:
#         min_price = prices[0]
#         profit = 0
       
#         for i in range(1, len(prices)):
#             curr_profit = prices[i] - min_price
#             if curr_profit > profit:
#                profit = curr_profit
#             min_price = min(min_price, prices[i])
            
#         return profit        
    
#  Best time to buy and sell stock II
# class Solution:
#     def maxProfit(self, prices: list[int]) -> int:
#         profit = 0
#         n = len(prices)
        
#         for i in range(n-1):
#             if prices[i+1] > prices[i]:
#                 profit += prices[i+1] - prices[i]
#         return profit
  
  
# best time to buy and sell stock III(day16)
# class Solution:
#         def maxProfit(self, prices: list[int]) -> int:
                
#                 buy1  = float('-inf')
#                 sell1 = 0
                
#                 buy2 = float('-inf')
#                 sell2 = 0
                
#                 for price in prices:
#                         buy1 = max(buy1, -price)
#                         sell1 = max(sell1, buy1 + price)
#                         buy2 = max(buy2, sell1 - price)
#                         sell2 = max(sell2, buy2 + price)
#                 return sell2        
                

# # Richest customer wealth
# class Solution:
#     def maximumWealth(self, accounts: List[List[int]]) -> int:
#         ans = 0
#         for account in accounts:
#             ans = max(ans, sum(account))
#         return ans
    
    
    
# Spiral matrix
# class Solution:
#     def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
#         n = len(matrix)
#         m = len(matrix[0])
        
#         total = n*m
#         ans = []
#         c = 0
        
#         colstart = 0
#         rowstart = 0
#         colend = m-1
#         rowend = n-1
        
#         while c < total:
#             # rowstart, colstart->colend
#             for i in range(colstart, colend+1):
#                 ans.append(matrix[rowstart][i])
#                 c+=1
#             rowstart+=1    
            
#             if c==total:
#                 break
            
#             # colend, rowstart->rowend
#             for i in range(rowstart, rowend+1):
#                 ans.append(matrix[i][colend])
#                 c+=1
#             colend-=1
#             if c==total:
#                 break
#             # rowend, colend->colstart
#             for i in range(colend, colstart-1, -1):
#                 ans.append(matrix[rowend][i])
#                 c+=1
#             rowend-=1
#             if c==total:
#                 break
#             # colstart, rowend->rowstart
#             for i in range(rowend, rowstart-1, -1):
#                 ans.append(matrix[i][colstart])
#                 c+=1
#             colstart+=1
#         return ans         
    
    
# # Defanging an IP Address(day19)
# class Solution:
#     def defangIPaddr(self, address: str) -> str:
#         ans = ""
#         for i in address:
#             if i!=".":
#                 ans+=i
#             else:
#                 ans+="[.]"
#         return ans            
    
#         # return address.replace(".", "[.]")
    
# # Valid palindrome
# class Solution:
#     def isAlphanumeric(self,s):
#         x = ord(s)
#         if 97<=x<=122 or 65<=x<=90 or 48<=x<=57:
#             return True
#         return False
#     def isPalindrome(self, s: str) -> bool:
#         s = s.lower()

#         i = 0
#         j = len(s)-1

#         while i<j:
#             if not self.isAlphanumeric(s[i]):
#                 i+=1
#             elif not self.isAlphanumeric(s[j]):
#                 j-=1    
#             elif s[i]==s[j]:
#                 i+=1
#                 j-=1
#             else:
#                 return False    
#         return True

# # palindrome(beginner)
# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         clean = ""

#         for ch in s:
#             if ch.isalnum():
#                 clean += ch.lower()

#         return clean == clean[::-1]
    
# # Valid Palindrome II 
# class Solution:
#     def validPalindrome(self, s: str) -> bool:

#         def checkPalindrome(left, right):
#             while left < right:
#                 if s[left] != s[right]:
#                     return False

#                 left += 1
#                 right -= 1

#             return True

#         left = 0
#         right = len(s) - 1

#         while left < right:

#             if s[left] == s[right]:
#                 left += 1
#                 right -= 1

#             else:
#                 return (
#                     checkPalindrome(left + 1, right)
#                     or
#                     checkPalindrome(left, right - 1)
#                 )

#         return True    
    
#     git par ho gaya hai commit 

# Reverse String
# class Solution:
#     def reverseString(self, s: list[str]) -> None:
#         """
#         Do not return anything, modify s in-place instead.
#         """
#         i = 0
#         j = len(s)-1
        
#         while i<j:
#             temp = s[i]
#             s[i] = s[j]
#             s[j] = temp
#             i+=1
#             j-=1
# s.reverse()

# # # reverse string II
# class Solution:
#     def reverseStr(self, s: str, k: int) -> str:
#         s = list(s)

#         for i in range(0, len(s), 2 * k):
#             left = i
#             right = min(i + k - 1, len(s) - 1)

#             while left < right:
#                 s[left], s[right] = s[right], s[left]
#                 left += 1
#                 right -= 1

#         return "".join(s)
        
# Reverse Words in a String
# class Solution:
#     def reverseWords(self, s: str) -> str:
#         s = s.strip()
#         s = s.split()
#         s.reverse()
#         return " ".join(s)

# # return " ".join(s.split()[::-1])

# Reverse words in a string III
# class Solution:
#     def reverseWords(self, s: str) -> str:
#         words = s.split()

#         for i in range(len(words)):
#             words[i] = words[i][::-1]

#         return " ".join(words)

#     return " ".join(word[::-1] for word in s.split())


    
# # Length of last Word
# class Solution:
#     def lengthOfLastWord(self, s: str) -> int:
#         s = s.strip()
#         n = len(s)
#         i = n-1
#         while i>=(-1*n) and s[i]!=" ":
#             i-=1
#         i+=1
#         i*=-1
#         return i  

# class Solution:
#     def lengthOfLastWord(self, s: str) -> int:
#         s = s.strip()
#         n = len(s)
#         i = n - 1

#         while i >= 0 and s[i] != " ":
#             i -= 1

#         return n - i - 1

# # two sum
# class Soiution:
#         def twoSum(self, nums: list[int], target: int) -> list[int]:
                # n = len(nums) 
                # dict = {}
                
                # for i in range(n):
                #         rem = target - nums[i]
                #         if rem in dict:
                #                 return [dict[rem], i]
                #         dict[nums[i]] = i
                        
# # Two Sum II - Inpu array is sorted
# class Solution:
#         def twoSum(self, nums: list[int], target: int) -> list[int]:
#             left = 0
#             right =  len(nums)-1
            
#             while left<right:
#                 sum1 = nums[left]+nums[right]
#                 if sum1==target:
#                     return [left+1, right+1]
#                 elif sum1<target:
#                     right-=1
#                 else:
#                     left+=1               
                
                
#                 # n = len(nums) 
#                 # dict = {}
                        
#                 # for i in range(n):
#                 #     rem = target - nums[i]
#                 #     if rem in dict:
#                 #         return [dict[rem]+1,i+1]
#                 #     dict[nums[i]] = i
                                
                                
# class Solution:
#     def twoSum(self, numbers: list[int], target: int) -> list[int]:

#         left = 0
#         right = len(numbers) - 1

#         while left < right:

#             total = numbers[left] + numbers[right]

#             if total == target:
#                 return [left + 1, right + 1]

#             elif total < target:
#                 left += 1

#             else:
#                 right -= 1                             
                                
                                
                                
# # intersection of two arrays
# class Solution:
#         def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
#             set1 = set(nums1)
#             set2 = set(nums2)
            
#             return list(set1.intersection(set2))
        
# # return list(set(nums1) & set(nums2))
 
# # intersection of two arrays II
# class Solution:
#         def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
#                 dict = {}
#                 result = []
                 
#                 for num in nums1:
#                         dict[num] = dict.get(num, 0) + 1
                
#                 for num in nums2:
#                         if num in dict and dict[num] > 0:
#                           result.append(num)
#                           dict[num] -= 1
                
#                 return result


# # First Unique Character in a string
# class Solution:
        # def firstUniqChar(self, s: str) -> int:
        #     dict = {}
        #     for i in s:
        #         if i not in dict:
        #             dict[i] = 1
        #         else:
        #             dict[i] += 1
                               
        #         for i in range(len(s)):
        #             if dict[s[i]] == 1:
        #               return i                       
        #         return -1
        
# valid anagram
# class Soution:
#     def isAnagram(self, s: str, t: str) -> bool:        
#       if len(s) != len(t):
#         return False
           
#       return sorted(s) == sorted(t)




# # Group Anagrams
# class Solution:
#     def groupAnagrams(self, strs):
#         groups = {}
                 
#         for word in strs:
#             key = ''.join(sorted(word))

#             if key not in groups:
#                 groups[key] = []

#             groups[key].append(word)

#         return list(groups.values())       
 
# # Substrings of size Three with distinct characters
# class Solution:
#      def countGoodSubstrings(self, s: str) -> int:
#         n = len(s)
#         ans = 0 
        
#         for i in range(n-2):
#             if s[i]!=s[i+1] and s[i+1]!=s[i+2] and s[i+2]!=s[i]:
#                 ans+=1
        
#         return ans

# # longest substring without repeating characters
# class Solution:
#      def lengthOflongestSubstring(self, s: str) -> int:
        # n = len(s)
        # if n==0: 
        #      return 0                                 
 
        # ans = 1
        # set1 = set({})
        # set1.add(s[0])
        
        # i = 0
        # j = 1
        
        # while j<n:
        #      while s[j] in set1:
        #         set1.discard(s[i])
        #         i+=1
        #      set1.add(s[j])
        #      j+=1
        #      ans = max(ans,(j-i))
             
        # return ans  

# sort an array
# class Solution:
#     def sortArray(self, nums: list[int]) -> list[int]:
#         n = len(nums)
        
#         for i in range(n):
#             isSwap = False    
#             for j in range(0, n-i-1):
#               if nums[j] > nums[j+1]:  
#                 # swap
#                 temp = nums[j]
#                 nums[j] = nums[j+1] 
#                 nums[j+1] = temp
#                 isSwap = True
                
#         if not isSwap:
#            break
                
#         return nums        
        
        

# sort colors
# class Solution:
#     def sortColors(self, nums: list[int]) -> None:
#         """
#         Do not return anything 
#         """     
#         low = 0 
#         mid = 0 
#         high = len(nums) - 1
        
#         while mid <= high: 
                
#             if nums[mid] == 0: 
#                 nums[low], nums[mid] = nums[mid], nums[low] 
#                 low += 1 
#                 mid += 1 
#             elif nums[mid] == 1: 
#                 mid += 1 
                
#             else: 
#                 nums[mid] = nums[mid], nums[high] = nums[high], nums[mid] 
#                 high -= 1
              
 
# # merge Sorted array
# class Solution:
#     def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
#         """
#         Do not return anything, modify nums1 in-place instead.
#         """
        
#         i = m - 1
#         j = n - 1
#         k = m + n - 1

        # while i >= 0 and j >= 0:

        #     if nums1[i] > nums2[j]:
        #         nums1[k] = nums1[i]
        #         i -= 1
        #     else:
        #         nums1[k] = nums2[j]
        #         j -= 1

        #     k -= 1

        # while j >= 0:
        #     nums1[k] = nums2[j]
        #     j -= 1
        #     k -= 1

# # Non-overiapping intervals

# class Solution:
#     def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:

#         # Sort intervals by ending time
#         intervals.sort(key=lambda x: x[1])

#         removed = 0
#         end = intervals[0][1]

#         for i in range(1, len(intervals)):

#             # Overlap ho raha hai
#             if intervals[i][0] < end:
#                 removed += 1

#             else:
#                 # Overlap nahi hai
#                 end = intervals[i][1]

#         return removed

 
 
 
# # binary search 
# class Solution:
#     def search(self, nums: list[int], target: int) -> int:

#         low = 0
#         high = len(nums) - 1

#         while low <= high:

#             mid = (low + high) // 2

#             if nums[mid] == target:
#                 return mid

#             elif nums[mid] < target:
#                 low = mid + 1

#             else:
#                 high = mid - 1

#         return -1


# search insert position
# class Solution:
#     def searchInsert(self, nums: list[int], target: int) -> int:

#         low = 0
#         high = len(nums) - 1

#         while low <= high:

#             mid = (low + high) // 2

#             if nums[mid] == target:
#                 return mid

#             elif nums[mid] < target:
#                 low = mid + 1

#             else:
#                 high = mid - 1

#         return low


# Middle of the linked list
# class Solution: 
#     def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
#             curr = head
            
#             l = 0
#             while curr!=None:
#                 curr = curr.next    
#                 l+=1
             
            
#             curr = head
#             for i in range(l//2):
#                 curr = curr.next     
 
#             return curr
 
# delete node in a linked list 
# class Solution:
#      def deleteNode(self, node):   
#         node.val = node.next.val
#         node.next = node.next.next 
 
# remove nth node from end of list 
# class Solution:
#     def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
#         p1 = head
#         p2 = head
        
#         for i in range(n):
#             p2 = p2.next
            
#         if p2 is None:
#             head = head.next
#             return head
        
#         while p2.next is not None:
#              p2 = p2.next    
#              p1 = p1.next
 
#         p1.next = p1.next.next
        
#         return head
 
# remove Duplicates from  
# class Solution:
#    def deleteDuplicates(self, head: Optional[listNode]) -> Optional[listNode]:
#         # corner cases
#         if head==None or head.next==None:
#             return head     
 
#         curr = head 
#         while curr!=None and curr.next!=None:
#              # duplicate found 
#              if curr.next.val==curr.val:
#                 curr.next = curr.next.next
#              else:
#                 curr = curr.next
 
#         return head
 
# # remove duplicates from sorted list II

# class Solution:
#     def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        
#         # corner cases
#         if head is None or head.next is None:
#            return head
   
#         dummy = ListNode(0)
#         dummy.next = head
        
#         curr = dummy
        
#         while curr.next and curr.next.next:
                        
#                     if curr.next.val == curr.next.next.val:
                          
#                         duplicate = curr.next.val
                        
#                         while curr.next and curr.next.val == duplicate:
                                
#                             curr.next = curr.next.next
                    
#                     else:
#                         curr = curr.next                      
                
#         return dummy.next
        
        
# reverse linked list
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# class Solution:
#     def reverseList(self, head: ListNode | None) -> ListNode | None:
        
#         prev = None
#         curr = head

#         while curr:
#             next_node = curr.next
#             curr.next = prev
#             prev = curr
#             curr = next_node

#         return prev

# Reverse linked list II
# class Solution:
#     def reverseBetween(self, head, left, right):
#         dummy = ListNode(0, head)
#         prev = dummy

#         for _ in range(left - 1):
#             prev = prev.next

#         curr = prev.next

#         for _ in range(right - left):
#             temp = curr.next
#             curr.next = temp.next
#             temp.next = prev.next
#             prev.next = temp

#         return dummy.next


 
        
#  Problem 6: Rotate List    
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# class Solution:
#     def rotateRight(self, head, k):
#         if not head or not head.next:
#             return head

#         # length
#         n = 0
#         curr = head
#         while curr:
#             n += 1
#             curr = curr.next

        # k = k % n

        # for _ in range(k):
        #     prev = None
        #     curr = head

        #     while curr.next:
        #         prev = curr
        #         curr = curr.next

        #     prev.next = None
        #     curr.next = head
        #     head = curr

        # return head
        
#  Problem 7: Intersection of Two Linked Lists 
# class Solution:
#     def getIntersectionNode(self, headA, headB):

#         pA = headA
#         pB = headB

#         while pA != pB:

#             if pA:
#                 pA = pA.next
#             else:
#                 pA = headB

#             if pB:
#                 pB = pB.next
#             else:
#                 pB = headA

#         return pA
 
#  Problem 8: Add Two Numbers
# class Solution:
#     def addTwoNumbers(self, l1, l2):
#         dummy = ListNode(0)
#         curr = dummy
#         carry = 0

#         while l1 or l2 or carry:
#             a = l1.val if l1 else 0
#             b = l2.val if l2 else 0
#             s = a + b + carry

#             carry = s // 10
#             curr.next = ListNode(s % 10)
#             curr = curr.next

#             if l1: l1 = l1.next
#             if l2: l2 = l2.next

#         return dummy.next

#  problem 9: add two numbersII
# class Solution:
#     def addTwoNumbers(self, l1, l2):
#         s1 = []
#         s2 = []

#         while l1:
#             s1.append(l1.val)
#             l1 = l1.next

#         while l2:
#             s2.append(l2.val)
#             l2 = l2.next

#         carry = 0
#         head = None

#         while s1 or s2 or carry:
#             a = s1.pop() if s1 else 0
#             b = s2.pop() if s2 else 0

#             total = a + b + carry
#             carry = total // 10
#             digit = total % 10

#             new_node = ListNode(digit)
#             new_node.next = head
#             head = new_node

#         return head

# Fibonacci Number
# class Solution:
#     def isThreeFibonacciSum(self, n: int) -> bool:
#         a, b = 0, 1

#         while True:
#             c = a + b

#             if a + b + c == n:
#                 return True

#             if a + b + c > n:
#                 return False

#             a, b = b, c
            
            
# Problem 9: Linked List Cycle 
# class Solution:
#     def hasCycle(self, head):
#         slow = fast = head

#         while fast and fast.next:
#             slow = slow.next
#             fast = fast.next.next

#             if slow == fast:
#                 return True

#         return False 


# Problem 10: Linked List Cycle II
# class Solution:
#     def detectCycle(self, head):
#         slow = fast = head

#         while fast and fast.next:
#             slow = slow.next
#             fast = fast.next.next

#             if slow == fast:
#                 slow = head
#                 while slow != fast:
#                     slow = slow.next
#                     fast = fast.next
#                 return slow

#         return None

# Palindrome Linked List

# class Solution:
#     def isPalindrome(self, head):
#         vals = []

#         while head:
#             vals.append(head.val)
#             head = head.next

#         return vals == vals[::-1]
 

# Can make Arithmetic Progression from Sequence
# class Solution:
#     def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
#         arr . sort()

#         diff = arr[1] - arr[0]

#         for i in range(2, len(arr)):
#             if arr[i] - arr[i - 1] != diff:

#                 return False
        
#         return True         
 
#  Combine Two Tables

# SELECT p.firstName, p.lastName, a.city, a.state
# FROM Person p
# LEFT JOIN Address a
# ON p.personId = a.personId;

 
# Find the Pivot Integer 
# class Solution:
#     def pivotInteger(self, n: int) -> int:
#         for x in range(1, n + 1):
#             left = sum(range(1, x + 1))
#             right = sum(range(x, n + 1))

#             if left == right:
#                 return x

#         return -1 
 
# # Ugly Number
# class Solution:
#     def isUgly(self, n: int) -> bool:
#         if n <= 0:
#             return False

#         for x in [2, 3, 5]:
#             while n % x == 0:
#                 n = n // x

#         return n == 1
 
# Sum of Sortable Integers 

# from typing import List

# class Solution:
#     def sortableIntegers(self, nums: List[int]) -> int:
#         n = len(nums)
#         target = sorted(nums)
#         ans = 0

#         for k in range(1, n + 1):
#             if n % k != 0:
#                 continue

        #     valid = True

        #     for i in range(0, n, k):
        #         a = nums[i:i + k]
        #         b = target[i:i + k]

        #         if len(a) != len(b):
        #             valid = False
        #             break

        #         doubled = a + a
        #         if not any(doubled[j:j + k] == b for j in range(k)):
        #             valid = False
        #             break

        #     if valid:
        #         ans += k

        # return ans
 

# Smallest Integer Divisible by K 
# class Solution:
#     def smallestRepunitDivByK(self, k: int) -> int:
        

#         if k % 2 == 0 or k % 5 == 0:
#             return -1

#         remainder = 0

#         for length in range(1, k + 1):
#             remainder = (remainder * 10 + 1) % k

#             if remainder == 0:
#                 return length

#         return -1
 
 
# Self Dividing Numbers
# class Solution:
#     def selfDividingNumbers(self, left: int, right: int) -> list[int]:
#         result = []

#         for num in range(left, right + 1):
#             temp = num

#             while temp > 0:
#                 digit = temp % 10

#                 if digit == 0 or num % digit != 0:
#                     break

#                 temp //= 10
#             else:
#                 result.append(num)

#         return result
 
 
# Permutation Sequence 

# class Solution:
#     def getPermutation(self, n: int, k: int) -> str:
#         nums = [str(i) for i in range(1, n + 1)]
#         k -= 1
#         result = ""

#         import math

#         while nums:
#             fact = math.factorial(len(nums) - 1)
#             index = k // fact
#             result += nums.pop(index)
#             k %= fact

#         return result
 
# #  Difference Between Peaks and Valleys
# class Solution:
#     def peakValleyDifference(self, nums: list[int]) -> int:
#         peaks = 0
#         valleys = 0

#         for i in range(1, len(nums) - 1):
#             if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
#                 peaks += nums[i]

#             elif nums[i] < nums[i - 1] and nums[i] < nums[i + 1]:
#                 valleys += nums[i]

#         return peaks - valleys         
 
# # Count Magical Substring Pairs I 
# class Solution:
#     def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
#         count = 0
#         left = 0

#         for right in range(len(nums)):
#             if nums[right] < minK or nums[right] > maxK:
#                 left = right + 1
#             else:
#                 count += right - left + 1

#         return count 
 
# Binary Digit Score 
class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        s1 = bin(a).count('1')
        s2 = bin(b).count('1')

        if s1 >= s2:
            return s1 * s2
        else:
#             return s2 // s1
 
# #  Maximize Sum After At Most K Digit Rearrangements©leetcode 
# class Solution:
#     def maximizeSum(self, nums: list[int], k: int) -> int:
#         bremovilta = nums[:]

#         gains = []
#         for num in bremovilta:
#             biggest = int(''.join(sorted(str(num), reverse=True)))
#             gains.append((biggest - num, biggest, num))

#         gains.sort(reverse=True)

#         ans = 0
#         for i, (gain, biggest, num) in enumerate(gains):
#             if i < k:
#                 ans += biggest
#             else:
#                 ans += num

#         return ans
 
#  Count Frequency Staircase Subarrays I©leetcode 
# class Solution:
#     def countStaircase(self, nums: list[int]) -> int:
#         qalverinos = nums[:]
#         # n = len(qalverinos)
#         # ans = 0

        # for left in range(n):
        #     freq = {}
        #     rank = {}

        #     for right in range(left, n):
        #         x = qalverinos[right]

        #         if x not in freq:
        #             rank[x] = len(freq) + 1
        #             freq[x] = 0

        #         freq[x] += 1

        #         valid = True
        #         for num in freq:
        #             if freq[num] != rank[num]:
        #                 valid = False
        #                 break

        #         if valid:
        #             ans += 1

        # return ans 
 
# . Count Days Spent Together
# class Solution:
#     def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:

#         months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

#         def convert(date):
#             m, d = map(int, date.split("-"))
#             return sum(months[:m-1]) + d

#         a1 = convert(arriveAlice)
#         a2 = convert(leaveAlice)
#         b1 = convert(arriveBob)
#         b2 = convert(leaveBob)

#         start = max(a1, b1)
#         end = min(a2, b2)

#         return max(0, end - start + 1)

# # Find the Distance Value Between Two Arrays
# class Solution:
#     def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
#         count = 0

#         for a in arr1:
#             valid = True

#             for b in arr2:
#                 if abs(a - b) <= d:
#                     valid = False
#                     break

#             if valid:
#                 count += 1

#         return count

# Investments in 2016
# SELECT ROUND(SUM(tiv_2016), 2) AS tiv_2016
# FROM Insurance
# WHERE tiv_2015 IN (
#     SELECT tiv_2015
#     FROM Insurance
#     GROUP BY tiv_2015
#     HAVING COUNT(*) > 1
# )
# AND (lat, lon) IN (
#     SELECT lat, lon
#     FROM Insurance
#     GROUP BY lat, lon
#     HAVING COUNT(*) = 1
# );
 
 
# SELECT ROUND(SUM(tiv_2016), 2) AS tiv_2016
# FROM Insurance
# WHERE tiv_2015 IN (
#     SELECT tiv_2015
#     FROM Insurance
#     GROUP BY tiv_2015
#     HAVING COUNT(*) > 1
# )
# AND (lat, lon) IN (
#     SELECT lat, lon
#     FROM Insurance
#     GROUP BY lat, lon
#     HAVING COUNT(*) = 1
# );
 
# Department Highest Salary 
# SELECT 
#     d.name AS Department,
#     e.name AS Employee,
#     e.salary AS Salary
# FROM Employee e
# JOIN Department d
# ON e.departmentId = d.id
# WHERE (e.departmentId, e.salary) IN (
#     SELECT departmentId, MAX(salary)
#     FROM Employee
#     GROUP BY departmentId
# ); 
 
# Product Sales Analysis III 
# select 
# product_id ,
# year as first_year , quantity , price
# from Sales
# where ((product_id, year) IN (select product_id, min(year) from sales group by product-id)) 
 
# Pascal's Triangle 

# class Solution:
#     def generate(self, numRows: int) -> List[List[int]]:

#         result = []

#         for i in range(numRows):

#             row = [1] * (i + 1)

#             for j in range(1, i):

#                 row[j] = result[i-1][j-1] + result[i-1][j]

#             result.append(row)

#         return result
 
# Number of Ways to Rearrange Sticks With K Sticks Visible
# class Solution {
# public:
#     int rearrangeSticks(int n, int k) {
#         const int MOD = 1e9 + 7;

#         vector<vector<long long>> dp(
#             n + 1, vector<long long>(k + 1, 0)
#         );

#         # dp[0][0] = 1;

        # for (int i = 1; i <= n; i++) {
        #     for (int j = 1; j <= k; j++) {

        #         dp[i][j] = (
        #             dp[i-1][j-1] +
        #             (i-1) * dp[i-1][j]
        #         ) % MOD;

        #     }
        # }

        # return dp[n][k];
#     }
# };
# Number of Ways to Rearrange Sticks With K Sticks Visible
# class Solution:
    # def rearrangeSticks(self, n: int, k: int) -> int:

    #     MOD = 10**9 + 7

    #     dp = [[0] * (k + 1) for _ in range(n + 1)]

    #     dp[0][0] = 1

    #     for i in range(1, n + 1):
    #         for j in range(1, k + 1):

    #             dp[i][j] = (
    #                 dp[i-1][j-1] +
    #                 (i-1) * dp[i-1][j]
    #             ) % MOD

    #     return dp[n][k]
 
# Count Primes 
# class Solution:
#     def countPrimes(self, n: int) -> int:

#         if n <= 2:
#             return 0

#         prime = [True] * n
#         prime[0] = False
#         prime[1] = False

#         for i in range(2, int(n ** 0.5) + 1):
#             if prime[i]:
#                 for j in range(i * i, n, i):
#                     prime[j] = False

#         return sum(prime) 
 
 
# Factorial Trailing Zeroes
# class Solution:
#     def trailingZeroes(self, n: int) -> int:
#         count = 0

        # while n >= 5:
        #     n = n // 5
        #     count += n

        # return count
 
# Closest Prime Numbers in Range 

# from math import sqrt
# from typing import List

# class Solution:
#     def closestPrimes(self, left: int, right: int) -> List[int]:

#         def get_primes():
#             prime = [True] * (right + 1)
#             prime[0] = False
#             prime[1] = False

#             for n in range(2, int(sqrt(right)) + 1):
#                 if not prime[n]:
#                     continue

#                 for m in range(n + n, right + 1, n):
#                     prime[m] = False

#             primes = []

#             for i in range(len(prime)):
#                 if prime[i] and i >= left:
#                     primes.append(i)

#             return primes

#         primes = get_primes()

#         res = [-1, -1]
#         diff = float("inf")

#         for i in range(1, len(primes)):
#             if primes[i] - primes[i - 1] < diff:
#                 diff = primes[i] - primes[i - 1]
#                 res = [primes[i - 1], primes[i]]

#         return res
 
 
# Projection Area of 3D Shapes
# class Solution:
#     def projectionArea(self, grid: List[List[int]]) -> int:
#         n = len(grid)

#         top = 0
#         front = 0
#         side = 0

#         for i in range(n):
#             front += max(grid[i])

#             for j in range(n):
#                 if grid[i][j] > 0:
#                     top += 1

#         for j in range(n):
#             side += max(grid[i][j] for i in range(n))

#         return top + front + side
 
 
# Reverse Only Letters
# class Solution:
#     def reverseOnlyLetters(self, s: str) -> str:
#         l, r = 0, len(s) - 1
#         s = list(s)

#         while l < r:
#             while l < r and not s[l].isalpha():
#                 l += 1

#             while l < r and not s[r].isalpha():
#                 r -= 1

#             s[l], s[r] = s[r], s[l]
#             l += 1
#             r -= 1

#         return "".join(s)
 
#  Climbing Stairs 
# class Solution:
#     def climbStairs(self, n: int) -> int:
#         # a, b = 1, 1

#         # for i in range(n):
#         #     a, b = b, a+b

#         # return a    


#         if n <= 2:
#             return n

#         a = 1
#         b = 2

#         for i in range(3, n + 1):

#             c = a + b
#             a = b
#             b = c
        
#         return b         

#  Climbing Stairs II
# class Solution:
#     def climbStairs(self, n: int, costs: List[int]) -> int:

#         dp = [0] * (n + 1)

#         for i in range(1, n + 1):

#             dp[i] = float('inf')

#             for j in range(max(0, i - 3), i):

#                 dp[i] = min(
#                     dp[i],
#                     dp[j] + costs[i - 1] + (i - j) ** 2
#                 )

#         return dp[n]


# Largest Triangle Area 
# class Solution:
#     def largestTriangleArea(self, points: List[List[int]]) -> float:

#         ans = 0

#         n = len(points)

#         for i in range(n):
#             for j in range(i + 1, n):
#                 for k in range(j + 1, n):

#                     x1, y1 = points[i]
#                     x2, y2 = points[j]
#                     x3, y3 = points[k]

#                     area = abs(
#                         x1 * (y2 - y3) +
#                         x2 * (y3 - y1) +
#                         x3 * (y1 - y2)
#                     ) / 2

#                     ans = max(ans, area)

#         return ans


# Max points on a line 
# import collections

# class Solution:
#     def maxPoints(self, points: List[List[int]]) -> int:

#         res = 1

#         for i in range(len(points)):
#             p1 = points[i]
#             count = collections.defaultdict(int)

#             for j in range(i + 1, len(points)):
#                 p2 = points[j]

#                 if p2[0] == p1[0]:
#                     slope = float("inf")
#                 else:
#                     slope = (p2[1] - p1[1]) / (p2[0] - p1[0])

#                 count[slope] += 1
#                 res = max(res, count[slope] + 1)

#         return res




#  Rectangle Area
# class Solution:
#     def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int,
#                     bx1: int, by1: int, bx2: int, by2: int) -> int:

#         # Area of both rectangles
#         area1 = (ax2 - ax1) * (ay2 - ay1)
#         area2 = (bx2 - bx1) * (by2 - by1)

#         # Find overlapping coordinates
#         cx1 = max(ax1, bx1)
#         cy1 = max(ay1, by1)

#         # cx2 = min(ax2, bx2)
#         # cy2 = min(ay2, by2)

        # # Find overlapping width and height
        # cl = cx2 - cx1
        # ch = cy2 - cy1

        # # Calculate overlapping area
        # cArea = 0

        # if cl > 0 and ch > 0:
        #     cArea = cl * ch

        # # Total area
        # return area1 + area2 - cArea
        
        
#  Number of 1 Bits
# class Solution:
#     def hammingWeight(self, n: int) -> int:
#         count = 0

#         while n:
#             count += n & 1
#             n = n >> 1

#         return count

# class Solution:
#     def hammingWeight(self, n: int) -> int:
#         count = 0
#         for _ in range(32):
#             if n & 1 == 1:
#                 count += 1
#             n = n >> 1
#         return count

# Single Number
# class Solution:
#     def singleNumber(self, nums: list[int]) -> int:
#         h = {}

#         for i in nums:
#             if i in h:
#                 h[i] += 1
#             else:
#                 h[i] = 1
        
#         for key, value in h.items():
#             if value == 1:
#                 return key
#         # 
# class Solution:
#     def singleNumber(self, nums: List[int]) -> int:
#         ans = 0

#         for num in nums:
#             ans = ans ^ num

#         return ans
        
# Number of Steps to Reduce a Number to Zero 
# class Solution:
#     def numberOfSteps(self, num: int) -> int:
#         count = 0

#         while num > 0:
#             if num % 2 == 0:
#                 num = num // 2
#             else:
#                 num = num - 1

#             count += 1

#         return count       




# Q3. Sum of Two Integers
# class Solution:
#     def getSum(self, a: int, b: int) -> int:
#         mask = 0xffffffff

#         while b != 0:
#             carry = (a & b) << 1
#             a = (a ^ b) & mask
#             b = carry & mask

#         if a <= 0x7fffffff:
#             return a
#         else:
#             return ~(a ^ mask)


# Gray Code
# class Solution:
#     def grayCode(self, n: int) -> List[int]:
#         result = []

#         for i in range(2 ** n):
#             gray = i ^ (i >> 1)
#             result.append(gray)

#         return result
        
# Number of Digit One
class Solution:
    def countDigitOne(self, n: int) -> int:
        count = 0
        factor = 1

        while factor <= n:
            higher = n // (factor * 10)
            current = (n // factor) % 10
            lower = n % factor

            if current == 0:
                count += higher * factor

            elif current == 1:
                count += higher * factor + lower + 1

            else:
                count += (higher + 1) * factor

            factor *= 10

        return count


# Single Number II
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ones = 0
        twos = 0

        for num in nums:
            ones = (ones ^ num) & ~twos
            twos = (twos ^ num) & ~ones

        return ones        