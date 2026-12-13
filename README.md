# Multi_robot_task_and_path_planning_algorithm

A Python implementation of the approach described in "Efficient Multi-Robot Task and Path Planning in Large-Scale Cluttered Environments" (IEEE Robotics and Automation Letters, 2025).

The implementation combines:

Obstacle-Vertex Search (OVS): A geometric path planner that generates collision-free paths around polygonal obstacles.

Cost Matrix Construction: Computes robot-to-task and task-to-task path costs using OVS.

Auction-Based Task Allocation: Allocates tasks among robots while balancing the maximum travel distance.



--> Obstacle-Vertex Search (OVS)

OVS is a geometric path-planning algorithm that finds collision-free paths between a starting point and a goal point in a 2D environment containing polygonal obstacles.

The algorithm works as follows:

Check whether the direct line connecting the current path node and the goal intersects any obstacles.

Identify the obstacles intersecting the direct path.

Examine suitable convex vertices of the intersecting obstacles.

Identify candidate vertices that allow collision-free connections.

Select the optimal candidate using the OVS geometric selection rule.

Add the selected vertex to the path and repeat the process until the goal is reached.

The obstacles are inflated to account for the robot radius and an additional safety margin.

OVS aims to generate near-optimal collision-free paths with lower computational complexity than visibility-graph-based approaches.

--> Cost Matrix Construction

The implementation uses OVS to calculate collision-free distances between robots and tasks.

Two types of cost information are constructed:

Robot-to-Task Costs

Distances between each robot's starting position and every task.

Task-to-Task Costs

Distances between pairs of tasks.

These costs are stored in matrices and used by the task-allocation algorithms.

Using actual collision-free path distances instead of straight-line Euclidean distances allows the allocation algorithm to account for obstacles during task assignment.

--> Auction-Based Task Allocation

The proposed LMTA policy uses an auction-based mechanism to distribute tasks among robots.

Each robot calculates a marginal reward (bid) for unallocated tasks based on the additional travel cost of accepting a task.

The algorithm incorporates a memory-aware strategy:

Robots store previously calculated bids.

If a robot's assigned task sequence has not changed, previously calculated information can be reused.

Unnecessary recalculation of marginal rewards is avoided.

Task allocation is updated iteratively through a consensus/review procedure.

The objective is to minimize the maximum travel cost among all robots, rather than simply minimizing the total distance travelled by the entire fleet.

The allocation also considers constraints such as:

Maximum number of tasks assigned to each robot.

Maximum allowable travel distance.

Every task being assigned to exactly one robot.