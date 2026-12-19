class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dt = defaultdict(list)
        grouped = []

        for i in strs:
            s = "".join(sorted(i))
            dt[s].append(i)


        for k in dt:
            grouped.append(dt[k])


        return grouped