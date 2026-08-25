class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        sortedMap = {}
        for index, word in enumerate(strs):
            sortedWord = "".join(sorted(word))
            if sortedWord in sortedMap:
                sortedMap[sortedWord].append(word)
            else:
                sortedMap[sortedWord] = [word]
        
        for key in sortedMap:
            result.append(sortedMap[key])
        
        return result