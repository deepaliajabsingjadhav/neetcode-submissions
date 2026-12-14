class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        key_List = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in key_List:
                key_List[key]=[]
            key_List[key].append(word)
        return list(key_List.values())
        