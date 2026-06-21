"""
A*路径规划算法实现
用于在二维网格环境中寻找从起点到终点的最优路径
"""

import numpy as np
import heapq
from typing import List, Tuple, Set, Optional


class AStar:
    """A*算法实现类"""

    def __init__(self, grid_size: Tuple[int, int], obstacles: List[Tuple[int, int]]):
        """
        初始化A*算法

        Args:
            grid_size: 网格大小 (width, height)
            obstacles: 障碍物坐标列表
        """
        self.width, self.height = grid_size
        self.obstacles = set(obstacles)
        self.open_list = []
        self.closed_list = set()
        self.g_scores = {}
        self.f_scores = {}
        self.came_from = {}
        self.nodes_explored = 0

    def is_valid(self, pos: Tuple[int, int]) -> bool:
        """
        检查位置是否有效

        Args:
            pos: 位置坐标 (x, y)

        Returns:
            位置是否有效
        """
        x, y = pos
        return (0 <= x < self.width and
                0 <= y < self.height and
                pos not in self.obstacles)

    def heuristic(self, pos: Tuple[int, int], goal: Tuple[int, int]) -> float:
        """
        启发式函数：使用曼哈顿距离

        Args:
            pos: 当前位置
            goal: 目标位置

        Returns:
            启发式估计值
        """
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

    def get_neighbors(self, pos: Tuple[int, int]) -> List[Tuple[int, int]]:
        """
        获取当前位置的所有有效邻居节点

        Args:
            pos: 当前位置

        Returns:
            有效邻居节点列表
        """
        x, y = pos
        # 8个方向的邻居（包括对角线）
        neighbors = [
            (x-1, y-1), (x, y-1), (x+1, y-1),
            (x-1, y),             (x+1, y),
            (x-1, y+1), (x, y+1), (x+1, y+1)
        ]

        # 过滤掉无效的邻居
        valid_neighbors = []
        for neighbor in neighbors:
            if self.is_valid(neighbor):
                # 检查对角线移动是否被障碍物阻挡
                dx = neighbor[0] - x
                dy = neighbor[1] - y
                if abs(dx) == 1 and abs(dy) == 1:
                    # 对角线移动时，检查相邻的两个格子
                    if (x + dx, y) not in self.obstacles and (x, y + dy) not in self.obstacles:
                        valid_neighbors.append(neighbor)
                else:
                    valid_neighbors.append(neighbor)

        return valid_neighbors

    def get_movement_cost(self, from_pos: Tuple[int, int], to_pos: Tuple[int, int]) -> float:
        """
        获取移动代价

        Args:
            from_pos: 起始位置
            to_pos: 目标位置

        Returns:
            移动代价
        """
        dx = abs(to_pos[0] - from_pos[0])
        dy = abs(to_pos[1] - from_pos[1])

        # 对角线移动代价为√2，直线移动代价为1
        if dx == 1 and dy == 1:
            return 1.414
        else:
            return 1.0

    def reconstruct_path(self, current: Tuple[int, int]) -> List[Tuple[int, int]]:
        """
        重建路径

        Args:
            current: 当前节点（目标节点）

        Returns:
            从起点到终点的路径列表
        """
        path = [current]
        while current in self.came_from:
            current = self.came_from[current]
            path.append(current)
        return path[::-1]

    def find_path(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Optional[List[Tuple[int, int]]]:
        """
        使用A*算法寻找从起点到终点的最优路径

        Args:
            start: 起点坐标
            goal: 终点坐标

        Returns:
            路径列表，如果找不到路径则返回None
        """
        # 检查起点和终点是否有效
        if not self.is_valid(start):
            print(f"错误：起点 {start} 无效")
            return None
        if not self.is_valid(goal):
            print(f"错误：终点 {goal} 无效")
            return None

        # 初始化
        self.open_list = []
        self.closed_list = set()
        self.g_scores = {start: 0}
        self.f_scores = {start: self.heuristic(start, goal)}
        self.came_from = {}
        self.nodes_explored = 0

        # 将起点加入开放列表
        heapq.heappush(self.open_list, (self.f_scores[start], start))

        while self.open_list:
            # 取出f值最小的节点
            current_f, current = heapq.heappop(self.open_list)
            self.nodes_explored += 1

            # 如果到达目标，返回路径
            if current == goal:
                return self.reconstruct_path(current)

            # 将当前节点加入关闭列表
            self.closed_list.add(current)

            # 探索邻居节点
            for neighbor in self.get_neighbors(current):
                # 跳过已在关闭列表中的节点
                if neighbor in self.closed_list:
                    continue

                # 计算从起点到邻居的代价
                tentative_g = self.g_scores[current] + self.get_movement_cost(current, neighbor)

                # 如果邻居不在开放列表中，或者找到了更优路径
                if neighbor not in self.g_scores or tentative_g < self.g_scores[neighbor]:
                    self.came_from[neighbor] = current
                    self.g_scores[neighbor] = tentative_g
                    self.f_scores[neighbor] = tentative_g + self.heuristic(neighbor, goal)

                    # 将邻居加入开放列表
                    heapq.heappush(self.open_list, (self.f_scores[neighbor], neighbor))

        # 没有找到路径
        print("未找到有效路径")
        return None

    def get_statistics(self) -> dict:
        """
        获取算法运行统计信息

        Returns:
            统计信息字典
        """
        return {
            'nodes_explored': self.nodes_explored,
            'path_length': len(self.came_from) if self.came_from else 0
        }


def test_astar():
    """测试A*算法"""
    # 创建测试地图
    grid_size = (20, 20)
    obstacles = [
        (5, 5), (5, 6), (5, 7), (5, 8), (5, 9),
        (10, 10), (10, 11), (10, 12), (10, 13), (10, 14),
        (15, 5), (15, 6), (15, 7), (16, 5), (16, 6), (16, 7)
    ]

    start = (0, 0)
    goal = (19, 19)

    # 运行A*算法
    astar = AStar(grid_size, obstacles)
    path = astar.find_path(start, goal)

    if path:
        print(f"找到路径，长度为: {len(path)}")
        print(f"探索节点数: {astar.nodes_explored}")
        print(f"路径: {path[:10]}...")  # 只显示前10个节点
    else:
        print("未找到路径")


if __name__ == "__main__":
    test_astar()
