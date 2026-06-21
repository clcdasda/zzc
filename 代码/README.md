# 机器人路径规划算法复现

## 项目简介

本项目实现了基于A*算法的机器人路径规划，用于解决二维环境下的路径规划问题。项目包含完整的算法实现、测试数据和可视化演示。

## 算法说明

A*算法是一种启发式搜索算法，广泛应用于路径规划领域。它结合了Dijkstra算法的最短路径保证和贪婪最佳优先搜索的高效性，通过启发式函数引导搜索方向，能够在保证找到最优路径的同时提高搜索效率。

### 算法核心要素

1. **开放列表（Open List）**：存储待探索的节点
2. **关闭列表（Closed List）**：存储已探索的节点
3. **启发式函数**：估计当前节点到目标节点的代价
4. **代价函数**：f(n) = g(n) + h(n)
   - g(n)：从起点到当前节点的实际代价
   - h(n)：从当前节点到目标节点的估计代价
   - f(n)：总估计代价

## 项目结构

```
代码/
├── README.md                    # 项目说明文档
├── requirements.txt             # Python依赖包
└── path_planning/              # 主代码目录
    ├── astar.py                # A*算法实现
    ├── visualization.py        # 可视化工具
    ├── main.py                 # 主程序入口
    └── test_data.py            # 测试数据生成
```

## 环境要求

- Python 3.7+
- NumPy
- Matplotlib

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行方法

### 1. 基本运行

运行主程序，使用默认地图进行路径规划：

```bash
cd 代码
python path_planning/main.py
```

### 2. 自定义地图

可以在 `test_data.py` 中修改地图配置，或直接在 `main.py` 中传入自定义地图：

```python
from path_planning.astar import AStar
from path_planning.visualization import visualize_path

# 创建自定义地图
grid_size = (20, 20)
start = (0, 0)
goal = (19, 19)
obstacles = [(5, 5), (5, 6), (5, 7), (10, 10), (10, 11), (10, 12)]

# 运行A*算法
astar = AStar(grid_size, obstacles)
path = astar.find_path(start, goal)

# 可视化结果
visualize_path(grid_size, obstacles, path, start, goal)
```

## 实验数据说明

### 测试场景

项目提供了三个测试场景：

1. **简单场景**：小型地图，少量障碍物
2. **中等场景**：中等地图，适量障碍物
3. **复杂场景**：大型地图，复杂障碍物布局

### 数据格式

- **地图**：二维网格，0表示可通行区域，1表示障碍物
- **起点和终点**：元组格式 (x, y)
- **路径**：坐标列表 [(x1, y1), (x2, y2), ...]

## 实验结果

运行程序后，会生成以下输出：

1. **控制台输出**：
   - 路径长度
   - 搜索节点数
   - 算法执行时间

2. **可视化结果**：
   - 地图显示
   - 障碍物标记
   - 规划路径绘制
   - 起点和终点标注

## 算法特点

### 优点
- 保证找到最优路径（如果存在）
- 搜索效率高，比Dijkstra算法更快
- 适用于各种复杂环境

### 局限性
- 在大规模地图中内存消耗较大
- 启发式函数的选择影响搜索效率
- 不适用于动态环境

## 改进方向

1. **动态路径规划**：结合D*算法处理动态障碍物
2. **多机器人路径规划**：扩展为多智能体系统
3. **三维路径规划**：扩展到三维空间
4. **路径平滑**：对规划路径进行平滑处理

## 参考资料

1. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. IEEE Transactions on Systems Science and Cybernetics.
2. LaValle, S. M. (2006). Planning algorithms. Cambridge university press.
3. A*算法详解：https://zh.wikipedia.org/wiki/A*%E6%90%9C%E5%AF%BB%E7%AE%97%E6%B3%95

## 作者

机器人控制技术课程大作业

## 许可证

本项目仅用于学习和教学目的。
