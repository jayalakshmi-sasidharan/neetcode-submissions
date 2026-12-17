class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        order = []
        visited = set()
        completed = set()
        hashMap = { i : [] for i in range(numCourses)}

        for crs, pre in prerequisites:
            hashMap[crs].append(pre)
        
        def dfs(crs):
            nonlocal order
            if crs in visited:
                return False
            if crs in completed:
                return True
            visited.add(crs)
            for pre in hashMap[crs]:
                if not dfs(pre): return False
            order.append(crs)
            visited.remove(crs)
            completed.add(crs)
            return True


        for crs in range(numCourses):
            if not dfs(crs): return []
        return order
        

        