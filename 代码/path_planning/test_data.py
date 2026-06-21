"""
测试数据生成模块
提供不同复杂度的测试场景
"""

import numpy as np
from typing import List, Tuple, Dict


def create_simple_map() -> Dict:
    """
    创建简单测试地图

    Returns:
        包含地图信息的字典
    """
    grid_size = (15, 15)
    obstacles = [
        (3, 3), (3, 4), (3, 5),
        (7, 7), (7, 8), (7, 9),
        (11, 5), (11, 6), (11, 7)
    ]
    start = (0, 0)
    goal = (14, 14)

    return {
        'grid_size': grid_size,
        'obstacles': obstacles,
        'start': start,
        'goal': goal,
        'name': 'Simple Map'
    }


def create_medium_map() -> Dict:
    """
    创建中等复杂度测试地图

    Returns:
        包含地图信息的字典
    """
    grid_size = (25, 25)
    obstacles = [
        # 障碍物组1
        (5, 5), (5, 6), (5, 7), (5, 8), (5, 9),
        # 障碍物组2
        (10, 10), (10, 11), (10, 12), (10, 13), (10, 14),
        (11, 10), (11, 11), (11, 12), (11, 13), (11, 14),
        # 障碍物组3
        (15, 5), (15, 6), (15, 7), (16, 5), (16, 6), (16, 7),
        # 障碍物组4
        (20, 15), (20, 16), (20, 17), (20, 18), (20, 19)
    ]
    start = (0, 0)
    goal = (24, 24)

    return {
        'grid_size': grid_size,
        'obstacles': obstacles,
        'start': start,
        'goal': goal,
        'name': 'Medium Map'
    }


def create_complex_map() -> Dict:
    """
    创建复杂测试地图

    Returns:
        包含地图信息的字典
    """
    grid_size = (30, 30)
    obstacles = []

    # 创建迷宫式障碍物
    # 水平墙
    for i in range(5, 25):
        obstacles.append((i, 10))
        obstacles.append((i, 20))

    # 垂直墙
    for j in range(5, 25):
        obstacles.append((10, j))
        obstacles.append((20, j))

    # 添加一些随机障碍物
    np.random.seed(42)
    random_obs = np.random.randint(0, 30, size=(20, 2))
    for obs in random_obs:
        if (obs[0], obs[1]) not in [(0, 0), (29, 29)]:  # 避免起点和终点
            obstacles.append((obs[0], obs[1]))

    start = (0, 0)
    goal = (29, 29)

    return {
        'grid_size': grid_size,
        'obstacles': obstacles,
        'start': start,
        'goal': goal,
        'name': 'Complex Map'
    }


def create_maze_map() -> Dict:
    """
    创建迷宫式测试地图

    Returns:
        包含地图信息的字典
    """
    grid_size = (20, 20)
    obstacles = []

    # 创建简单迷宫
    # 外墙
    for i in range(20):
        if i != 0 and i != 19:  # 留出入口
            obstacles.append((i, 0))
            obstacles.append((i, 19))
            obstacles.append((0, i))
            obstacles.append((19, i))

    # 内部墙壁
    for i in range(2, 18, 4):
        for j in range(2, 16):
            obstacles.append((i, j))

    for i in range(4, 18, 4):
        for j in range(4, 18):
            obstacles.append((i, j))

    start = (1, 1)
    goal = (18, 18)

    return {
        'grid_size': grid_size,
        'obstacles': obstacles,
        'start': start,
        'goal': goal,
        'name': 'Maze Map'
    }


def create_custom_map(width: int, height: int,
                     obstacle_density: float = 0.2,
                     seed: int = 42) -> Dict:
    """
    创建自定义随机地图

    Args:
        width: 地图宽度
        height: 地图高度
        obstacle_density: 障碍物密度 (0-1)
        seed: 随机种子

    Returns:
        包含地图信息的字典
    """
    np.random.seed(seed)

    # 生成随机障碍物
    total_cells = width * height
    num_obstacles = int(total_cells * obstacle_density)

    obstacles = []
    while len(obstacles) < num_obstacles:
        x = np.random.randint(0, width)
        y = np.random.randint(0, height)
        pos = (x, y)

        # 避免在起点和终点附近放置障碍物
        if (pos not in obstacles and
            pos != (0, 0) and pos != (width-1, height-1) and
            abs(x) + abs(y) > 2 and
            abs(x - (width-1)) + abs(y - (height-1)) > 2):
            obstacles.append(pos)

    start = (0, 0)
    goal = (width - 1, height - 1)

    return {
        'grid_size': (width, height),
        'obstacles': obstacles,
        'start': start,
        'goal': goal,
        'name': f'Custom Map ({width}x{height})'
    }


def get_all_test_maps() -> List[Dict]:
    """
    获取所有测试地图

    Returns:
        测试地图列表
    """
    return [
        create_simple_map(),
        create_medium_map(),
        create_complex_map(),
        create_maze_map()
    ]


def print_map_info(map_data: Dict):
    """
    打印地图信息

    Args:
        map_data: 地图数据字典
    """
    print(f"\n地图名称: {map_data['name']}")
    print(f"地图大小: {map_data['grid_size']}")
    print(f"起点: {map_data['start']}")
    print(f"终点: {map_data['goal']}")
    print(f"障碍物数量: {len(map_data['obstacles'])}")


def visualize_map(map_data: Dict):
    """
    可视化地图（仅显示障碍物，不显示路径）

    Args:
        map_data: 地图数据字典
    """
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches

    fig, ax = plt.subplots(1, 1, figsize=(8, 8))

    grid_size = map_data['grid_size']
    obstacles = map_data['obstacles']
    start = map_data['start']
    goal = map_data['goal']

    # 设置坐标轴
    ax.set_xlim(-0.5, grid_size[0] - 0.5)
    ax.set_ylim(-0.5, grid_size[1] - 0.5)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    ax.set_title(map_data['name'], fontsize=14, fontweight='bold')

    # 绘制障碍物
    for obs in obstacles:
        rect = patches.Rectangle((obs[0] - 0.5, obs[1] - 0.5), 1, 1,
                                 linewidth=1, edgecolor='black',
                                 facecolor='gray')
        ax.add_patch(rect)

    # 绘制起点和终点
    start_circle = plt.Circle(start, 0.3, color='green', zorder=5)
    goal_circle = plt.Circle(goal, 0.3, color='red', zorder=5)
    ax.add_patch(start_circle)
    ax.add_patch(goal_circle)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # 测试所有地图
    test_maps = get_all_test_maps()

    for map_data in test_maps:
        print_map_info(map_data)

    # 可视化第一个地图
    visualize_map(test_maps[0])
