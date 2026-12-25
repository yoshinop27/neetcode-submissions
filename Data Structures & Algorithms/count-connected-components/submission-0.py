class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        components = [[i] for i in range(n)]
        for left, right in edges:
            # claim an old left and right
            o_left, o_right = left, right
            # find the component right belongs to
            while not isinstance(components[right], list):
                right = components[right]
            # add that component to left
            while not isinstance(components[left], list):
                left = components[left]
            # check for membership
            if right in components[left]:
                continue
            # update to point at head if not already head
            if o_left != left:
                components[o_left] = left
            if o_right != right:
                components[o_right] = left
            # add components together
            components[left].extend(components[right])
            # change head
            components[right] = left
        
        # count number of components
        res = 0
        for component in components:
            if isinstance(component, list):
                res += 1
        return res

