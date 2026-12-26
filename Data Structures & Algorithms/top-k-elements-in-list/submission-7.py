"""
       input: array of integers: nums, integer: k 
       return: k most frequent elements in the array -> in an array with the elements

       notes: input can be unsorted, answer is guaranteed to be unique

       questions:
       [6, 6, 7, 7] where k = 1, this is not a possible input? yes, no tie-breaking condition allowed
       [6, 6, 7, 7] where k = 2 is possible since no tie breaking to consider

       range of k? 1 to number of distnct elements in nums (so at most n = len(nums) for all distinct elements)

       valid input always? array cannot be empty? k >= 1

       first thought: freq map, key: distinct element, val: freq and then sort by map values turn the keys into list and pop k times
       the time is O(mlogm + n) -> m is number of unique elements for the sort, n is number of total elements in the array to create freq map
       O(n) to create the freq map

       second thought: since 1 <= k <= len(nums) in worst case what if we use an indices of an array as a sorter so like index 1 is for any element that appears once
       then the solution is:
       1. freq map -> to count occurences
       2. counter nested array -> indices represent num occur, sub array is the elements
       3. then reverse iterate through the counter nested array and pop elements and push to results array while len of results array <= k
       4. return results array

       time is O(n) since we only iterate linearly
       space is still O(n) due to freq map

       will do both solutions to practice
       
       """
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = {}
        for num in nums:
            if num not in freqs:
                freqs[num] = 1
            else:
                freqs[num] += 1
        counter = [[] for i in range(len(nums) + 1)]
        for num in freqs:
            counter[freqs[num]].append(num)
        results = []
        for i in range(len(counter) - 1, 0, -1):
            for num in counter[i]:
                results.append(num)
                if len(results) == k:
                    return results

        return results