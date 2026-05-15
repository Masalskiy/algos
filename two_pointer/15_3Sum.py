class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        
        # Запихнуть числа в мапу {число: set(id массива где повторяются значение)}
        # Идем указателями слева и справа 
        # Складываем найденное
        # Ищем в мапе значение, которое при складывании даст 0. Оно не должно быть = с указателем слева ли справа
        index = {}
        for i in range(len(nums)):
            index.setdefault(nums[i], set()).update(i)
            
        left = 0
        right = len(nums)-1
        
        while left<right:
            