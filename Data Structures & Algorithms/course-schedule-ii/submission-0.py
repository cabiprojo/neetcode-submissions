class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # iterate through numCourses

        # get the prereqs for each course
        prereqs = {i : [] for i in range(numCourses)}

        for crs, pre in prerequisites:
            prereqs[crs].append(pre)

        order = []
        visiting, visited = set(), set()

        def dfs(course):
            if course in visiting:
                return False
            if course in visited:
                return True

            visiting.add(course)
            for pre in prereqs[course]:
                if not dfs(pre):
                    return False
            visiting.remove(course)

            visited.add(course)
            order.append(course)
            return True

        for c in range(numCourses):
            if not dfs(c):
                return []

        return order
        