"""
路径规划可视化工具
用于可视化地图、障碍物和规划路径
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from typing import List, Tuple, Optional
import time


def visualize_path(grid_size: Tuple[int, int],
                   obstacles: List[Tuple[int, int]],
                   path: Optional[List[Tuple[int, int]]],
                   start: Tuple[int, int],
                   goal: Tuple[int, int],
                   save_path: Optional[str] = None,
                   show_animation: bool = False):
    """
    可视化路径规划结果

    Args:
        grid_size: 网格大小 (width, height)
        obstacles: 障碍物坐标列表
        path: 规划路径
        start: 起点坐标
        goal: 终点坐标
        save_path: 图片保存路径
        show_animation: 是否显示动画
    """
    fig, ax = plt.subplots(1, 1, figsize=(10, 10))

    # 设置坐标轴
    ax.set_xlim(-0.5, grid_size[0] - 0.5)
    ax.set_ylim(-0.5, grid_size[1] - 0.5)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    ax.set_xlabel('X', fontsize=12)
    ax.set_ylabel('Y', fontsize=12)
    ax.set_title('A* Path Planning Result', fontsize=14, fontweight='bold')

    # 绘制网格背景
    for i in range(grid_size[0]):
        for j in range(grid_size[1]):
            rect = patches.Rectangle((i - 0.5, j - 0.5), 1, 1,
                                     linewidth=0.5, edgecolor='lightgray',
                                     facecolor='white')
            ax.add_patch(rect)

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

    # 添加起点和终点标签
    ax.text(start[0], start[1] + 0.7, 'Start', ha='center', fontsize=10, fontweight='bold')
    ax.text(goal[0], goal[1] + 0.7, 'Goal', ha='center', fontsize=10, fontweight='bold')

    # 绘制路径
    if path:
        path_x = [pos[0] for pos in path]
        path_y = [pos[1] for pos in path]

        if show_animation:
            # 动画显示
            for i in range(len(path)):
                ax.plot(path_x[:i+1], path_y[:i+1], 'b-', linewidth=2, zorder=3)
                ax.plot(path_x[i], path_y[i], 'bo', markersize=6, zorder=4)
                plt.pause(0.1)
        else:
            # 静态显示
            ax.plot(path_x, path_y, 'b-', linewidth=2, zorder=3, label='Path')
            ax.plot(path_x, path_y, 'bo', markersize=4, zorder=4)

        # 添加路径信息
        path_length = len(path)
        ax.text(0.02, 0.98, f'Path Length: {path_length}',
                transform=ax.transAxes, fontsize=10,
                verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    # 添加图例
    legend_elements = [
        patches.Patch(facecolor='gray', edgecolor='black', label='Obstacle'),
        patches.Patch(facecolor='green', label='Start'),
        patches.Patch(facecolor='red', label='Goal'),
        plt.Line2D([0], [0], color='blue', linewidth=2, label='Path')
    ]
    ax.legend(handles=legend_elements, loc='upper right')

    plt.tight_layout()

    # 保存图片
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"图片已保存至: {save_path}")

    plt.show()


def visualize_comparison(grid_size: Tuple[int, int],
                        obstacles: List[Tuple[int, int]],
                        paths: dict,
                        start: Tuple[int, int],
                        goal: Tuple[int, int],
                        save_path: Optional[str] = None):
    """
    比较不同算法的路径规划结果

    Args:
        grid_size: 网格大小
        obstacles: 障碍物列表
        paths: 路径字典 {'算法名称': 路径}
        start: 起点
        goal: 终点
        save_path: 保存路径
    """
    fig, ax = plt.subplots(1, 1, figsize=(12, 10))

    # 设置坐标轴
    ax.set_xlim(-0.5, grid_size[0] - 0.5)
    ax.set_ylim(-0.5, grid_size[1] - 0.5)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    ax.set_xlabel('X', fontsize=12)
    ax.set_ylabel('Y', fontsize=12)
    ax.set_title('Path Planning Comparison', fontsize=14, fontweight='bold')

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

    # 绘制不同算法的路径
    colors = ['blue', 'orange', 'purple', 'cyan']
    for i, (algo_name, path) in enumerate(paths.items()):
        if path:
            path_x = [pos[0] for pos in path]
            path_y = [pos[1] for pos in path]
            ax.plot(path_x, path_y, color=colors[i % len(colors)],
                   linewidth=2, label=f'{algo_name} (Length: {len(path)})')

    ax.legend(loc='upper right')
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"对比图片已保存至: {save_path}")

    plt.show()


def create_animation(grid_size: Tuple[int, int],
                    obstacles: List[Tuple[int, int]],
                    path: List[Tuple[int, int]],
                    start: Tuple[int, int],
                    goal: Tuple[int, int],
                    save_path: Optional[str] = None):
    """
    创建路径规划动画

    Args:
        grid_size: 网格大小
        obstacles: 障碍物列表
        path: 路径
        start: 起点
        goal: 终点
        save_path: 保存路径
    """
    fig, ax = plt.subplots(1, 1, figsize=(10, 10))

    # 设置坐标轴
    ax.set_xlim(-0.5, grid_size[0] - 0.5)
    ax.set_ylim(-0.5, grid_size[1] - 0.5)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    ax.set_xlabel('X', fontsize=12)
    ax.set_ylabel('Y', fontsize=12)
    ax.set_title('A* Path Planning Animation', fontsize=14, fontweight='bold')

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

    # 动画路径
    path_x = [pos[0] for pos in path]
    path_y = [pos[1] for pos in path]

    line, = ax.plot([], [], 'b-', linewidth=2, zorder=3)
    point, = ax.plot([], [], 'bo', markersize=8, zorder=4)

    def init():
        line.set_data([], [])
        point.set_data([], [])
        return line, point

    def animate(i):
        line.set_data(path_x[:i+1], path_y[:i+1])
        point.set_data([path_x[i]], [path_y[i]])
        return line, point

    from matplotlib.animation import FuncAnimation
    anim = FuncAnimation(fig, animate, init_func=init,
                        frames=len(path), interval=100, blit=True)

    if save_path:
        anim.save(save_path, writer='pillow', fps=10)
        print(f"动画已保存至: {save_path}")

    plt.show()


if __name__ == "__main__":
    # 测试可视化功能
    grid_size = (20, 20)
    obstacles = [(5, 5), (5, 6), (5, 7), (10, 10), (10, 11)]
    path = [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]
    start = (0, 0)
    goal = (19, 19)

    visualize_path(grid_size, obstacles, path, start, goal)
