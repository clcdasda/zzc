"""
配置文件
存储算法和可视化相关的配置参数
"""

# A*算法配置
ASTAR_CONFIG = {
    'allow_diagonal': True,  # 是否允许对角线移动
    'diagonal_cost': 1.414,  # 对角线移动代价
    'straight_cost': 1.0,    # 直线移动代价
}

# 可视化配置
VISUALIZATION_CONFIG = {
    'figure_size': (10, 10),
    'dpi': 300,
    'grid_alpha': 0.3,
    'path_line_width': 2,
    'marker_size': 4,
    'obstacle_color': 'gray',
    'start_color': 'green',
    'goal_color': 'red',
    'path_color': 'blue',
}

# 测试配置
TEST_CONFIG = {
    'default_map_size': (20, 20),
    'default_obstacle_density': 0.2,
    'random_seed': 42,
    'animation_interval': 100,  # 毫秒
}

# 性能测试配置
PERFORMANCE_CONFIG = {
    'test_sizes': [(10, 10), (20, 20), (30, 30), (40, 40), (50, 50)],
    'test_densities': [0.1, 0.2, 0.3],
    'num_runs': 3,  # 每个配置运行的次数
}

# 文件保存配置
SAVE_CONFIG = {
    'save_results': True,
    'save_path': './results/',
    'image_format': 'png',
    'animation_format': 'gif',
}
