class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap=defaultdict(list)
        for i in strs:
            count=[0]*26
            for x in i:
                count[ord(x)-ord('a')]+=1
            hmap[tuple(count)].append(i)
        return list(hmap.values())        