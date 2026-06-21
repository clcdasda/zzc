"""
A*路径规划主程序
演示如何使用A*算法进行路径规划
"""

import time
import sys
import os

# 添加父目录到路径，以便导入模块
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from path_planning.astar import AStar
from path_planning.visualization import visualize_path
from path_planning.test_data import (
    create_simple_map,
    create_medium_map,
    create_complex_map,
    create_maze_map,
    get_all_test_maps,
    print_map_info
)


def run_single_test(map_data: dict, show_visualization: bool = True):
    """
    运行单个测试场景

    Args:
        map_data: 地图数据
        show_visualization: 是否显示可视化结果
    """
    print(f"\n{'='*60}")
    print(f"测试场景: {map_data['name']}")
    print(f"{'='*60}")

    # 打印地图信息
    print_map_info(map_data)

    # 创建A*算法实例
    astar = AStar(map_data['grid_size'], map_data['obstacles'])

    # 运行算法并计时
    start_time = time.time()
    path = astar.find_path(map_data['start'], map_data['goal'])
    end_time = time.time()

    # 输出结果
    if path:
        print(f"\n✓ 找到路径!")
        print(f"  路径长度: {len(path)} 个节点")
        print(f"  探索节点数: {astar.nodes_explored}")
        print(f"  计算时间: {(end_time - start_time)*1000:.2f} 毫秒")

        # 计算路径总距离
        total_distance = 0
        for i in range(len(path) - 1):
            dx = abs(path[i+1][0] - path[i][0])
            dy = abs(path[i+1][1] - path[i][1])
            if dx == 1 and dy == 1:
                total_distance += 1.414  # 对角线距离
            else:
                total_distance += 1.0  # 直线距离
        print(f"  实际距离: {total_distance:.2f}")

        # 显示可视化结果
        if show_visualization:
            visualize_path(
                map_data['grid_size'],
                map_data['obstacles'],
                path,
                map_data['start'],
                map_data['goal']
            )
    else:
        print(f"\n✗ 未找到有效路径")

    return path is not None


def run_all_tests():
    """运行所有测试场景"""
    print("\n" + "="*60)
    print("A*路径规划算法测试")
    print("="*60)

    test_maps = get_all_test_maps()
    results = []

    for i, map_data in enumerate(test_maps, 1):
        print(f"\n[{i}/{len(test_maps)}] 运行测试...")
        success = run_single_test(map_data, show_visualization=False)
        results.append({
            'name': map_data['name'],
            'success': success,
            'grid_size': map_data['grid_size'],
            'obstacles': len(map_data['obstacles'])
        })

    # 打印总结
    print("\n" + "="*60)
    print("测试总结")
    print("="*60)

    success_count = sum(1 for r in results if r['success'])
    print(f"总测试数: {len(results)}")
    print(f"成功数: {success_count}")
    print(f"失败数: {len(results) - success_count}")

    print("\n详细结果:")
    for i, result in enumerate(results, 1):
        status = "✓ 成功" if result['success'] else "✗ 失败"
        print(f"{i}. {result['name']:20s} - {status}")
        print(f"   地图大小: {result['grid_size']}, 障碍物: {result['obstacles']}")


def interactive_demo():
    """交互式演示"""
    print("\n" + "="*60)
    print("A*路径规划交互式演示")
    print("="*60)

    print("\n可用的测试场景:")
    test_maps = get_all_test_maps()
    for i, map_data in enumerate(test_maps, 1):
        print(f"{i}. {map_data['name']} ({map_data['grid_size'][0]}x{map_data['grid_size'][1]})")

    print("\n请选择测试场景 (1-4), 或输入 0 退出:")

    while True:
        try:
            choice = int(input("\n请输入选择: "))

            if choice == 0:
                print("退出演示")
                break
            elif 1 <= choice <= len(test_maps):
                run_single_test(test_maps[choice - 1], show_visualization=True)
            else:
                print("无效选择，请重新输入")
        except ValueError:
            print("请输入有效数字")
        except KeyboardInterrupt:
            print("\n\n演示已中断")
            break


def performance_test():
    """性能测试"""
    print("\n" + "="*60)
    print("A*算法性能测试")
    print("="*60)

    from path_planning.test_data import create_custom_map

    # 测试不同大小的地图
    sizes = [(10, 10), (20, 20), (30, 30), (40, 40), (50, 50)]
    densities = [0.1, 0.2, 0.3]

    print("\n测试不同地图大小和障碍物密度:")
    print(f"{'地图大小':<15} {'密度':<10} {'时间(ms)':<15} {'路径长度':<15} {'状态'}")
    print("-" * 70)

    for size in sizes:
        for density in densities:
            map_data = create_custom_map(size[0], size[1], density)

            astar = AStar(map_data['grid_size'], map_data['obstacles'])

            start_time = time.time()
            path = astar.find_path(map_data['start'], map_data['goal'])
            end_time = time.time()

            elapsed_time = (end_time - start_time) * 1000
            path_length = len(path) if path else 0
            status = "成功" if path else "失败"

            print(f"{str(size):<15} {density:<10.1f} {elapsed_time:<15.2f} {path_length:<15} {status}")


def main():
    """主函数"""
    print("\n" + "="*60)
    print("机器人路径规划 - A*算法实现")
    print("="*60)

    print("\n请选择运行模式:")
    print("1. 运行所有测试")
    print("2. 交互式演示")
    print("3. 性能测试")
    print("4. 运行单个测试（简单地图）")
    print("0. 退出")

    try:
        choice = int(input("\n请输入选择: "))

        if choice == 1:
            run_all_tests()
        elif choice == 2:
            interactive_demo()
        elif choice == 3:
            performance_test()
        elif choice == 4:
            run_single_test(create_simple_map(), show_visualization=True)
        elif choice == 0:
            print("退出程序")
        else:
            print("无效选择")
    except ValueError:
        print("请输入有效数字")
    except KeyboardInterrupt:
        print("\n\n程序已中断")


if __name__ == "__main__":
    main()
