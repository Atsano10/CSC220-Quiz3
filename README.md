<h1 align="center">QUIZ 3: Searching</h1>

<p align="center">
  <b>LeetCode Interview Prep</b><br>
  <b>CSC 22000-P: Algorithms</b> • Fall 2026
</p>
<p align="center">
  <b>Contributors:</b> Apostolos Tsano, Junyu Chen, Haoyang Liang
</p>

---

## Instructions

**Format:** Groups of 3–4 students.

**Submission:**

1. Write working code.
2. Upload the code to a public GitHub repository.
3. Submit the Repository URL to Brightspace.

**Presentation:** Select one person from the group to explain your approach (**Space Complexity**, **Time Complexity**, and **Logic**) in 2 minutes.

---

## Question 1: Breadth-First Search (Ref: CLRS 22.2)

### Problem: Number of Islands (LeetCode #200)

**Concept:** Connected Components / BFS Traversal

**Problem Statement:** Given an `m × n` 2D binary grid which represents a map of `'1'`s (land) and `'0'`s (water), return the number of islands. An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically.

**Link:** https://leetcode.com/problems/number-of-islands/

- **Time Complexity:** O(m times n)
- **Space Complexity:** O(m times n)
---

## Question 2: Depth-First Search (Ref: CLRS 22.3)

### Problem: Course Schedule II (LeetCode #210)

**Concept:** DFS / Topological Sort / Edge Classification

**Problem Statement:** There are a total of `numCourses` courses you have to take. Some courses have prerequisites. Return the ordering of courses you should take to finish all courses. If there are multiple valid answers, return any of them. If it is impossible, return an empty array.

**Link:** https://leetcode.com/problems/course-schedule-ii/

- **Time Complexity:** O(V + E), where V is the number of courses and E is the number of prereqs.
- **Space Complexity:** O(V + E), for the graph and queue.
---

* Used AI for formatting the README using markdown and simple HTML code.
