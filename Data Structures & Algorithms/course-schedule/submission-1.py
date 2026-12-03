class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        indegree = defaultdict(int)
        nodes = set()
        for i in range(numCourses):
            indegree[i]

        q = deque()
        for prereq in prerequisites:
            dest, source = prereq
            nodes.add(source)
            nodes.add(dest)
        
        for n in nodes:
            indegree[n]=0

        for prereq in prerequisites:
            dest, source = prereq  
            adj[source].append(dest)
            indegree[dest] += 1
        
        for k,v in indegree.items():
            if v == 0:
                q.append(k)
        res = []
        while q:
            node = q.popleft()
            res.append(node)
            for nei in adj[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        print(res)
        return len(res) == numCourses







        