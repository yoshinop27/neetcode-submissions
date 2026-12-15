from collections import defaultdict
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        classes = defaultdict(list)
        prereqs = defaultdict(list)
        # a graph represented by courses
        for course, pre in prerequisites:
            classes[course].append(pre)
            prereqs[pre].append(course)
        
        # q to work from 
        q = []
        for course in range(numCourses):
            if course not in classes:
                q.append(course)
        path = []
        while q:
            cur = q.pop()
            path.append(cur)
            # remove from courses prereq list containing cur
            for course in prereqs[cur]:
                # remove cur from prereqs and add if empty
                classes[course].remove(cur)
                if not classes[course]:
                    q.append(course)
        if len(path) == numCourses:
            return path
        return []

        