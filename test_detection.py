# # def reverse(a):
# #     return (a[::-1])
# # print(reverse("Hello World!"))

# use = [1,2,3,4,5,6,7,8,9,10]
# def user(l):
#     for i in range(len(l)):
#         if l[i] == max(l) - 1:
#             return l
# print(user(use))  # This will print the list containing the entered number

nums = [2, 7, 11, 15]
target = 18

seen = {}

for i in range(len(nums)):
    need = target - nums[i]
    if need in seen:
        print([seen[need],i])
    else:
        seen[nums[i]] = i

# class Solution:
#     def twoSum(self, nums: list[int], target: int) -> list[int]:
#         seen = {}
#         for i, num in enumerate(nums):
#             need = target - num
#             if need in seen:
#                 return [seen[need], i]
#             seen[num] = i

# s = "MCMXCIV"

# roman = {
#     'I': 1,
#     'V': 5,
#     'X': 10,
#     'L': 50,
#     'C': 100,
#     'D': 500,
#     'M': 1000
# }

# total = 0
# for i in range(len(s)):
#     if i < len(s)-1 and roman[s[i]] < roman[s[i+1]]:
#         total -= roman[s[i]]
#     else:
#         total += roman[s[i]]
# print(total) 

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for dup in nums:
            if dup in seen:
                return True
            seen.add(dup)
        return False        
nums = [1,2,3,1]
Solution = Solution()
print(Solution.hasDuplicate(nums))

