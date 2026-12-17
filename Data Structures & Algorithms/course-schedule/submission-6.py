class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = set()
        hashMap = { i: [] for i in range(numCourses)}

        for crs, pre in prerequisites:
            hashMap[crs].append(pre)
        
        def dfs(crs):
            if crs in visited:
                return False
            if hashMap[crs] == []:
                return True
            visited.add(crs)
            for pre in hashMap[crs]:
                if not dfs(pre):
                    return False
            visited.remove(crs)
            hashMap[crs]= []
            return True

        for cr in range(numCourses):
            if not dfs(cr): return False
        return True

        