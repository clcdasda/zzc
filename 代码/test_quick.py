"""
快速测试脚本
验证代码是否可以正常运行
"""

import sys
import os

# 添加路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """测试模块导入"""
    print("测试模块导入...")
    try:
        from path_planning import AStar, visualize_path, create_simple_map
        print("✓ 模块导入成功")
        return True
    except ImportError as e:
        print(f"✗ 模块导入失败: {e}")
        return False


def test_astar_basic():
    """测试A*算法基本功能"""
    print("\n测试A*算法基本功能...")
    try:
        from path_planning import AStar

        # 创建简单测试
        grid_size = (10, 10)
        obstacles = [(5, 5), (5, 6)]
        start = (0, 0)
        goal = (9, 9)

        astar = AStar(grid_size, obstacles)
        path = astar.find_path(start, goal)

        if path:
            print(f"✓ A*算法运行成功，找到路径长度: {len(path)}")
            return True
        else:
            print("✗ A*算法运行失败，未找到路径")
            return False
    except Exception as e:
        print(f"✗ A*算法运行出错: {e}")
        return False


def test_data_generation():
    """测试数据生成"""
    print("\n测试数据生成...")
    try:
        from path_planning import create_simple_map, create_medium_map

        simple_map = create_simple_map()
        medium_map = create_medium_map()

        if (simple_map and medium_map and
            'grid_size' in simple_map and
            'obstacles' in simple_map):
            print("✓ 数据生成成功")
            return True
        else:
            print("✗ 数据生成失败")
            return False
    except Exception as e:
        print(f"✗ 数据生成出错: {e}")
        return False


def run_quick_test():
    """运行快速测试"""
    print("="*60)
    print("快速测试脚本")
    print("="*60)

    tests = [
        ("模块导入", test_imports),
        ("A*算法", test_astar_basic),
        ("数据生成", test_data_generation),
    ]

    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"测试 '{name}' 出现异常: {e}")
            results.append((name, False))

    # 打印总结
    print("\n" + "="*60)
    print("测试总结")
    print("="*60)

    success_count = sum(1 for _, result in results if result)
    total_count = len(results)

    for name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{name:20s} {status}")

    print(f"\n总计: {success_count}/{total_count} 测试通过")

    if success_count == total_count:
        print("\n🎉 所有测试通过！代码可以正常运行。")
    else:
        print("\n⚠️  部分测试失败，请检查代码。")


if __name__ == "__main__":
    run_quick_test()
