"""
使用示例
展示如何使用A*路径规划算法
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from path_planning import AStar, visualize_path, create_simple_map


def example_1_basic_usage():
    """示例1: 基本使用"""
    print("\n示例1: 基本使用")
    print("-" * 40)

    # 创建简单地图
    map_data = create_simple_map()

    # 运行A*算法
    astar = AStar(map_data['grid_size'], map_data['obstacles'])
    path = astar.find_path(map_data['start'], map_data['goal'])

    # 输出结果
    if path:
        print(f"找到路径，长度: {len(path)}")
        print(f"探索节点数: {astar.nodes_explored}")

        # 可视化
        visualize_path(
            map_data['grid_size'],
            map_data['obstacles'],
            path,
            map_data['start'],
            map_data['goal']
        )
    else:
        print("未找到路径")


def example_2_custom_map():
    """示例2: 自定义地图"""
    print("\n示例2: 自定义地图")
    print("-" * 40)

    # 自定义地图参数
    grid_size = (15, 15)
    obstacles = [
        (3, 3), (3, 4), (3, 5),
        (7, 7), (7, 8), (7, 9),
        (11, 11), (11, 12), (11, 13)
    ]
    start = (0, 0)
    goal = (14, 14)

    # 运行算法
    astar = AStar(grid_size, obstacles)
    path = astar.find_path(start, goal)

    if path:
        print(f"找到路径，长度: {len(path)}")
        visualize_path(grid_size, obstacles, path, start, goal)
    else:
        print("未找到路径")


def example_3_multiple_goals():
    """示例3: 多目标点"""
    print("\n示例3: 多目标点")
    print("-" * 40)

    grid_size = (20, 20)
    obstacles = [(5, 5), (5, 6), (5, 7), (10, 10), (10, 11)]
    start = (0, 0)
    goals = [(19, 19), (10, 15), (15, 10)]

    astar = AStar(grid_size, obstacles)

    for i, goal in enumerate(goals, 1):
        print(f"\n目标 {i}: {goal}")
        path = astar.find_path(start, goal)

        if path:
            print(f"  路径长度: {len(path)}")
            print(f"  探索节点数: {astar.nodes_explored}")
        else:
            print(f"  未找到路径")


def example_4_save_results():
    """示例4: 保存结果"""
    print("\n示例4: 保存结果")
    print("-" * 40)

    map_data = create_simple_map()
    astar = AStar(map_data['grid_size'], map_data['obstacles'])
    path = astar.find_path(map_data['start'], map_data['goal'])

    if path:
        # 保存可视化结果
        import os
        save_dir = "./results"
        os.makedirs(save_dir, exist_ok=True)

        visualize_path(
            map_data['grid_size'],
            map_data['obstacles'],
            path,
            map_data['start'],
            map_data['goal'],
            save_path=f"{save_dir}/path_result.png"
        )

        # 保存路径数据
        with open(f"{save_dir}/path_data.txt", 'w') as f:
            f.write(f"路径长度: {len(path)}\n")
            f.write(f"探索节点数: {astar.nodes_explored}\n")
            f.write(f"路径坐标:\n")
            for i, pos in enumerate(path, 1):
                f.write(f"{i}. {pos}\n")

        print(f"结果已保存到 {save_dir} 目录")


def example_5_compare_heuristics():
    """示例5: 比较不同启发式函数"""
    print("\n示例5: 比较不同启发式函数")
    print("-" * 40)

    map_data = create_simple_map()

    # 这里可以扩展实现不同的启发式函数
    # 目前使用默认的曼哈顿距离

    astar = AStar(map_data['grid_size'], map_data['obstacles'])
    path = astar.find_path(map_data['start'], map_data['goal'])

    if path:
        print(f"曼哈顿距离启发式:")
        print(f"  路径长度: {len(path)}")
        print(f"  探索节点数: {astar.nodes_explored}")


def run_all_examples():
    """运行所有示例"""
    print("\n" + "="*60)
    print("A*路径规划算法使用示例")
    print("="*60)

    examples = [
        ("基本使用", example_1_basic_usage),
        ("自定义地图", example_2_custom_map),
        ("多目标点", example_3_multiple_goals),
        ("保存结果", example_4_save_results),
        ("比较启发式", example_5_compare_heuristics),
    ]

    print("\n可用示例:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"{i}. {name}")

    print("\n请选择示例 (1-5), 或输入 0 运行所有示例:")

    try:
        choice = int(input("请输入选择: "))

        if choice == 0:
            for name, func in examples:
                try:
                    func()
                except Exception as e:
                    print(f"运行示例 '{name}' 时出错: {e}")
        elif 1 <= choice <= len(examples):
            examples[choice - 1][1]()
        else:
            print("无效选择")
    except ValueError:
        print("请输入有效数字")
    except KeyboardInterrupt:
        print("\n\n示例已中断")


if __name__ == "__main__":
    run_all_examples()
