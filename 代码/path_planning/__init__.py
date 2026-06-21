"""
路径规划模块
包含A*算法实现、可视化工具和测试数据
"""

from .astar import AStar
from .visualization import visualize_path
from .test_data import (
    create_simple_map,
    create_medium_map,
    create_complex_map,
    create_maze_map,
    get_all_test_maps
)

__version__ = '1.0.0'
__author__ = '机器人控制技术课程'

__all__ = [
    'AStar',
    'visualize_path',
    'create_simple_map',
    'create_medium_map',
    'create_complex_map',
    'create_maze_map',
    'get_all_test_maps',
]
