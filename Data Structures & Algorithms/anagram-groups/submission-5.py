class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        map_of_maps = {}
        def create_hash(string):
            hashmap = {}
            for i in string:
                if not hashmap.get(i):
                    hashmap[i] = 1
                else:
                    hashmap[i] += 1
            return tuple(sorted(hashmap.items()))

        for i in strs:
            mapping = create_hash(i)
            if not map_of_maps.get(mapping):
                map_of_maps[mapping] = [i]
            else:
                lisz = map_of_maps.get(mapping)
                lisz.append(i)
                map_of_maps[mapping] = lisz
        res = []
        for i in map_of_maps.items():
            print(i)
        for i in map_of_maps.values():
            res.append(i)
        return res




        