from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        input: array of strings
        return a list of sublists that group all anagrams together

        anagram: string that contains the exact same characters as another string but order of characters can be different
        questions:
        - all elements in list are valid strings. ->yes
        - are they consisting  only of all lowercase letters -> yes 
        - for anagram definition is it saying both content (type of letters) and number are same? like stop is anagram of pots but top is not? -> yes
        - what to do with empty list or an empty string as one of the strs -> empty just return empty list, empty string return list with sublist that contains empty string

        first thought: create a map. key: sorted version of the first string of that type encountered: value is a list of every string with that anagram. for every anagram encountered after the first one compare the sorted version with the keys in the map
        then loop through this map and create the result list with the values of the map
        ex: O(nlogn) for each sort * m since we have to do this m times space is O(m * n)

        example 1: {"act": ["act", "cat"], "opst": ["pots", "tops"]}

        should I try to code this? I do have some potential ideas to improve this...
        since it is only 26 letters we could also use some sort of frequency counter for the first of a distinct anagram as the key then compare the count to subsequent anagrams with this. the key needs to be immutable for python so we would use a tuple of the frequencies 
        space is then O(m) for the number of strings that end up stored
        time is O(m * n) since we do have to iterate through each character of each string
        
        """
        result = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            result[tuple(count)].append(s)
        return list(result.values())