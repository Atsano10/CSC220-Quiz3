# Course Schedule II - Leetcode #210
# @author Apostolso

from collections import defaultdict, deque

class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        graph = defaultdict(list) # Creates a graph for each class and the classes that follow.
        in_degree = [0] * numCourses # How many classes are needed 

        # iterate every pair 
        for course, prereq in prerequisites:
            graph[prereq].append(course) # add an edge between the prereq and course
            in_degree[course] += 1 # increase the prereq counter

        # create a queue based on # of degree. No pre req first
        queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
        result = [] # this is how we need to take the courses.
        
        # iterate if there are courses we need to take
        while queue:
            current = queue.popleft() 
            result.append(current)

            # check all the courses that depended on the current course
            for neighbor in graph[current]:
                in_degree[neighbor] -= 1 # we can move on
                if in_degree[neighbor] == 0: # no prereq left
                    queue.append(neighbor) # we add it

        return result if len(result) == numCourses else [] # return the courses in the correct order we need to take.

# 
# Time Complexity will be O(V+E) where V is the number of courses and E will be the number of prerequisites.
# Space Complexity will also be O(V+E) for the graph and for the queue.
# 
# We can use Kahn's Algorithm, which is a BFS topological sort, in which we first built a graph
# and tracked the in-degree of each course (how many prerequisites it has). We put every course
# whose in-degree == 0 into a queue, because those courses have no prerequisites and can be taken right away.
#
# We started by making a graph that lists each class and the classes that come after it, 
# plus a counter for how many prereqs each class needs.
# We go through each of the pairs, write each one in the graph, and add 1 to the counter of the class that needs the prereq. 
# Then we put every class with 0 prereqs into a queue. We take classes out of the queue one at a time and add them to our order.
# Each time, we lower the counter of every class that was waiting on it, and any class that reaches 0 joins the queue. 
# At the end, if our order has all the classes, we return it; otherwise there's a cycle, so we return an empty list.
# 

        
