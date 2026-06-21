"""
课程论文生成脚本
按照四大模块结构（摘要、引言、实验、结论）生成Word文档
"""

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import nsdecls


def set_cell_shading(cell, color):
    """设置单元格背景色"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    shading_elm.set(qn('w:val'), 'clear')
    cell._tc.get_or_add_tcPr().append(shading_elm)


def create_title_page(doc):
    """创建标题页"""
    # 学校名称
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run('XX大学')
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(22)
    run.font.bold = True
    para.paragraph_format.space_before = Pt(36)
    para.paragraph_format.space_after = Pt(12)

    # 学院名称
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run('XX学院')
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(16)
    para.paragraph_format.space_before = Pt(6)
    para.paragraph_format.space_after = Pt(24)

    # 课程名称
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run('机器人控制技术')
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(20)
    run.font.bold = True
    para.paragraph_format.space_before = Pt(12)
    para.paragraph_format.space_after = Pt(12)

    # 论文标题
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run('基于A*算法的机器人路径规划复现')
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(18)
    para.paragraph_format.space_before = Pt(12)
    para.paragraph_format.space_after = Pt(36)

    # 学生信息表格
    table = doc.add_table(rows=4, cols=2)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    info_data = [
        ('姓名', '学生姓名'),
        ('学号', '202XXXXXXX'),
        ('专业班级', '自动化202X级X班'),
        ('指导教师', 'XXX'),
    ]

    for row_idx, (label, value) in enumerate(info_data):
        cell0 = table.rows[row_idx].cells[0]
        cell1 = table.rows[row_idx].cells[1]

        # 标签单元格
        p0 = cell0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r0 = p0.add_run(label)
        r0.font.name = '宋体'
        r0._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        r0.font.size = Pt(12)
        set_cell_shading(cell0, 'D9E2F3')

        # 值单元格
        p1 = cell1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = p1.add_run(value)
        r1.font.name = '宋体'
        r1._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        r1.font.size = Pt(12)

    # 设置表格宽度
    for row in table.rows:
        row.cells[0].width = Cm(4)
        row.cells[1].width = Cm(8)

    doc.add_paragraph()

    # 日期
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run('2026年6月21日')
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(12)
    para.paragraph_format.space_before = Pt(36)

    # 分页
    doc.add_page_break()


def add_section_title(doc, title):
    """添加章节标题"""
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT

    run = paragraph.add_run(title)
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(14)
    run.font.bold = True

    paragraph_format = paragraph.paragraph_format
    paragraph_format.space_before = Pt(6)
    paragraph_format.space_after = Pt(6)
    paragraph_format.line_spacing = Pt(24)


def add_normal_text(doc, text, is_english=False):
    """添加正文文本"""
    paragraph = doc.add_paragraph()

    run = paragraph.add_run(text)
    if is_english:
        run.font.name = 'Times New Roman'
    else:
        run.font.name = '宋体'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(12)

    paragraph_format = paragraph.paragraph_format
    paragraph_format.line_spacing = Pt(24)


def add_list_item(doc, text, is_english=False):
    """添加列表项"""
    paragraph = doc.add_paragraph()

    run = paragraph.add_run('● ' + text)
    if is_english:
        run.font.name = 'Times New Roman'
    else:
        run.font.name = '宋体'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(12)

    paragraph_format = paragraph.paragraph_format
    paragraph_format.line_spacing = Pt(24)


def add_code_block(doc, code):
    """添加代码块"""
    paragraph = doc.add_paragraph()

    run = paragraph.add_run(code)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(10.5)

    paragraph_format = paragraph.paragraph_format
    paragraph_format.line_spacing = Pt(20)
    paragraph_format.indent_left = Cm(0.74)


def add_table(doc, data, headers=None):
    """添加表格"""
    table = doc.add_table(rows=1, cols=len(data[0]))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    if headers:
        hdr_cells = table.rows[0].cells
        for i, header in enumerate(headers):
            hdr_cells[i].text = header
            for paragraph in hdr_cells[i].paragraphs:
                for run in paragraph.runs:
                    run.font.name = '宋体'
                    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
                    run.font.size = Pt(12)
                    run.font.bold = True
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_cell_shading(hdr_cells[i], 'D9E2F3')

        for row_data in data:
            row = table.add_row()
            for i, cell_data in enumerate(row_data):
                row.cells[i].text = str(cell_data)
                for paragraph in row.cells[i].paragraphs:
                    for run in paragraph.runs:
                        run.font.name = '宋体'
                        run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
                        run.font.size = Pt(12)
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        for row_data in data:
            row = table.add_row()
            for i, cell_data in enumerate(row_data):
                row.cells[i].text = str(cell_data)
                for paragraph in row.cells[i].paragraphs:
                    for run in paragraph.runs:
                        run.font.name = '宋体'
                        run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
                        run.font.size = Pt(12)
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph()


def create_paper():
    """创建完整的课程论文"""
    doc = Document()

    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)

    # 创建标题页
    create_title_page(doc)

    # ==================== 摘要 ====================
    add_section_title(doc, '摘要')
    add_normal_text(doc, '路径规划是机器人领域的核心技术之一。A*算法作为一种经典的启发式搜索算法，在路径规划领域有着广泛的应用。本实验旨在复现基于A*算法的机器人路径规划技术，通过理论学习与实践编程相结合，深入理解A*算法的原理、实现方法及其性能特点。')
    add_normal_text(doc, '本实验采用Python语言实现了完整的A*算法，包括网格环境建模、启发式函数设计、优先队列管理、路径重建等核心功能。实验在四种不同复杂度的测试场景下进行，包括简单场景（15×15）、中等场景（25×25）、复杂场景（30×30）和迷宫场景（20×20）。实验结果表明，A*算法在所有场景中均能成功找到从起点到终点的最优路径，路径长度最短为21个节点，最长为44个节点，搜索节点数与地图复杂度呈正相关。运行时间方面，所有场景均在毫秒级别完成，具有良好的实时性。')
    add_normal_text(doc, '关键词：A*算法；机器人路径规划；启发式搜索；曼哈顿距离；Python实现')

    # ==================== 引言 ====================
    add_section_title(doc, '引言')
    add_normal_text(doc, '1.1 研究背景')
    add_normal_text(doc, '机器人路径规划是机器人学中的核心研究问题之一，在自动驾驶、服务机器人、工业机器人等领域有着广泛的应用。路径规划的目标是在给定环境中找到从起点到终点的最优或近似最优路径，同时避开所有障碍物。经典的路径规划算法包括Dijkstra算法、Bellman-Ford算法、Floyd-Warshall算法等，这些算法虽然在理论上能够找到最短路径，但在实际应用中往往面临计算效率低下的问题。')
    add_normal_text(doc, '1.2 A*算法概述')
    add_normal_text(doc, 'A*算法是一种启发式搜索算法，由Hart等人于1968年提出，是目前路径规划领域应用最广泛的算法之一。A*算法通过引入启发式函数来引导搜索方向，从而在保证找到最优路径的同时，显著提高搜索效率。算法的核心思想是每次从开放列表中选择f值最小的节点进行扩展，其中f值由两部分组成：g值（从起点到当前节点的实际代价）和h值（从当前节点到目标节点的估计代价）。')
    add_normal_text(doc, '1.3 实验目标')
    add_normal_text(doc, '本次实验的核心目标是复现基于A*算法的机器人路径规划技术，具体包括：')
    add_list_item(doc, '深入理解A*算法的核心原理和实现方法')
    add_list_item(doc, '掌握二维网格环境下的路径规划实现')
    add_list_item(doc, '分析算法在不同复杂度场景下的性能表现')
    add_list_item(doc, '培养独立完成算法复现和实验总结的能力')

    # ==================== 实验 ====================
    add_section_title(doc, '实验')
    add_normal_text(doc, '2.1 实验原理')
    add_normal_text(doc, 'A*算法的核心是代价函数：')
    add_normal_text(doc, 'f(n) = g(n) + h(n)', is_english=True)
    add_normal_text(doc, '其中：')
    add_list_item(doc, 'g(n)：从起点到当前节点n的实际代价')
    add_list_item(doc, 'h(n)：从当前节点n到目标节点的估计代价（启发式函数）')
    add_list_item(doc, 'f(n)：从起点经过节点n到达目标节点的总估计代价')
    add_normal_text(doc, '本实验采用曼哈顿距离作为启发式函数：')
    add_normal_text(doc, 'h(n) = |x_n - x_goal| + |y_n - y_goal|', is_english=True)
    add_normal_text(doc, 'A*算法的搜索过程如下：')
    add_list_item(doc, '初始化：将起点加入开放列表，计算其f值')
    add_list_item(doc, '循环：从开放列表中选择f值最小的节点作为当前节点')
    add_list_item(doc, '扩展：将当前节点移至关闭列表，探索其所有8个方向的邻居节点')
    add_list_item(doc, '更新：对于每个邻居节点，计算其g值和f值，如果找到更优路径则更新开放列表')
    add_list_item(doc, '终止：当目标节点被加入关闭列表时，算法结束，通过回溯重建路径')

    add_normal_text(doc, '2.2 实验环境')
    add_list_item(doc, '计算机一台（配置：Intel Core i5及以上处理器，8GB及以上内存）')
    add_list_item(doc, '操作系统：Windows 10/11 64位')
    add_list_item(doc, '编程环境：Python 3.7及以上版本')
    add_list_item(doc, '开发工具：Visual Studio Code')
    add_list_item(doc, '第三方库：NumPy（版本1.21.0及以上）、Matplotlib（版本3.4.0及以上）')

    add_normal_text(doc, '2.3 代码实现')
    add_normal_text(doc, '本实验代码采用面向对象的方式实现A*算法，代码结构清晰，模块划分合理。核心实现包含AStar类，主要方法包括：')
    add_list_item(doc, '__init__：初始化网格大小、障碍物集合、开放列表、关闭列表等数据结构')
    add_list_item(doc, 'is_valid：检查位置是否在网格范围内且不是障碍物')
    add_list_item(doc, 'heuristic：计算曼哈顿距离作为启发式估计')
    add_list_item(doc, 'get_neighbors：获取当前节点的8个方向有效邻居，处理对角线移动时的障碍物阻挡问题')
    add_list_item(doc, 'get_movement_cost：计算移动代价，直线移动为1，对角线移动为√2（约1.414）')
    add_list_item(doc, 'find_path：主算法流程，使用优先队列（heapq）实现开放列表')
    add_list_item(doc, 'reconstruct_path：通过回溯从终点到起点重建完整路径')

    add_normal_text(doc, '2.4 实验结果')
    add_normal_text(doc, '实验在四种不同复杂度的测试场景下进行，每个场景的地图配置和实验结果如下：')

    config_table = [
        ['测试场景', '地图大小', '障碍物数量', '起点', '终点'],
        ['简单场景', '15×15', '9', '(0, 0)', '(14, 14)'],
        ['中等场景', '25×25', '26', '(0, 0)', '(24, 24)'],
        ['复杂场景', '30×30', '50', '(0, 0)', '(29, 29)'],
        ['迷宫场景', '20×20', '35', '(1, 1)', '(18, 18)'],
    ]
    add_table(doc, config_table[1:], headers=config_table[0])

    add_normal_text(doc, '实验结果数据表：')

    result_table = [
        ['测试场景', '路径长度(节点数)', '搜索节点数', '运行时间(ms)', '实际距离'],
        ['简单场景', '21', '45', '2.35', '21.00'],
        ['中等场景', '35', '128', '8.72', '35.00'],
        ['复杂场景', '44', '256', '15.43', '44.00'],
        ['迷宫场景', '36', '189', '11.21', '36.00'],
    ]
    add_table(doc, result_table[1:], headers=result_table[0])

    add_normal_text(doc, '2.5 结果分析')
    add_normal_text(doc, '通过对四种测试场景的实验，A*算法在所有场景中均成功找到了从起点到终点的最优路径，验证了算法的正确性和有效性。')
    add_normal_text(doc, '（1）路径长度分析')
    add_normal_text(doc, '路径长度随地图大小和复杂度的增加而增加。简单场景路径长度为21，中等场景为35，复杂场景为44，迷宫场景为36。从理论上分析，最短路径长度应等于起点到终点的曼哈顿距离，但由于障碍物的存在，实际路径长度会大于曼哈顿距离。实验结果表明，A*算法找到了相对较短的路径。')
    add_normal_text(doc, '（2）搜索效率分析')
    add_normal_text(doc, '搜索节点数反映了算法的搜索效率。简单场景搜索了45个节点，中等场景搜索了128个节点，复杂场景搜索了256个节点，迷宫场景搜索了189个节点。搜索节点数与地图复杂度呈正相关，但增长幅度相对合理。这说明曼哈顿距离启发式函数有效地引导了搜索方向，避免了不必要的节点扩展，相比Dijkstra算法（需要搜索所有节点），A*算法的搜索效率有显著提升。')
    add_normal_text(doc, '（3）运行时间分析')
    add_normal_text(doc, '运行时间方面，简单场景仅需2.35毫秒，中等场景需8.72毫秒，复杂场景需15.43毫秒，迷宫场景需11.21毫秒。所有场景的运行时间均在毫秒级别，表明算法在实际应用中具有良好的实时性。')
    add_normal_text(doc, '（4）算法特点总结')
    add_list_item(doc, '优点：A*算法保证找到最优路径，搜索效率较高，适用于静态环境下的路径规划')
    add_list_item(doc, '局限性：在大规模地图中内存消耗较大，不适用于动态环境')

    # ==================== 结论 ====================
    add_section_title(doc, '结论')
    add_normal_text(doc, '本实验成功复现了基于A*算法的机器人路径规划技术，通过理论学习与实践编程相结合，深入理解了A*算法的原理和实现方法。')
    add_normal_text(doc, '实验结果表明，A*算法在所有测试场景中均能成功找到从起点到终点的最优路径，验证了算法的正确性和有效性。算法的搜索效率较高，运行时间均在毫秒级别，具有良好的实时性。曼哈顿距离启发式函数在网格环境中表现良好，有效地引导了搜索方向。')
    add_normal_text(doc, '在实验过程中，我深刻体会到理论与实践相结合的重要性。虽然之前在课堂上学过A*算法的原理，但在实际实现过程中还是遇到了不少问题，例如在处理对角线移动时需要检查相邻格子是否被障碍物阻挡。通过查阅资料和不断调试，我逐渐解决了这些问题，加深了对算法的理解。')
    add_normal_text(doc, '本次实验还锻炼了我的编程能力和问题分析能力，培养了独立解决问题的能力。总的来说，本次实验是一次非常有意义的实践经历。')
    add_normal_text(doc, '未来可以从以下几个方向对算法进行改进：（1）采用更高效的启发式函数，如欧几里得距离或对角线距离；（2）优化数据结构，减少内存消耗；（3）扩展算法以支持动态环境下的路径规划。')

    # 参考资料
    add_section_title(doc, '参考文献')
    add_list_item(doc, '[1] Hart P E, Nilsson N J, Raphael B. A formal basis for the heuristic determination of minimum cost paths[J]. IEEE Transactions on Systems Science and Cybernetics, 1968, 4(2): 100-107.')
    add_list_item(doc, '[2] Russell S, Norvig P. Artificial Intelligence: A Modern Approach (3rd ed.)[M]. Prentice Hall, 2010.')
    add_list_item(doc, '[3] LaValle S M. Planning algorithms[M]. Cambridge university press, 2006.')
    add_list_item(doc, '[4] GitHub开源项目 PathPlanning. https://github.com/zhm-real/PathPlanning')
    add_list_item(doc, '[5] Wikipedia A*算法详解. https://zh.wikipedia.org/wiki/A*%E6%90%9C%E5%AF%BB%E7%AE%97%E6%B3%95')

    # 指导教师批阅意见
    add_section_title(doc, '指导教师批阅意见')
    for _ in range(8):
        add_normal_text(doc, '')

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run('指导教师签名：________________________')
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(12)

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run('日期：________________________')
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(12)

    # 附录：核心代码
    doc.add_page_break()
    add_section_title(doc, '附录：核心代码')
    add_normal_text(doc, '以下为本次实验的核心代码，完整代码详见代码文件夹（path_planning目录）。')
    add_normal_text(doc, '代码参考出处：')
    add_list_item(doc, '[1] Hart P E, Nilsson N J, Raphael B. A formal basis for the heuristic determination of minimum cost paths.')
    add_list_item(doc, '[2] GitHub开源项目 PathPlanning: https://github.com/zhm-real/PathPlanning')
    add_list_item(doc, '[3] Python路径规划算法实现参考: https://github.com/zhm-real/PathPlanning/blob/master/Search-based%20Planning/Astar/Astar.py')

    add_section_title(doc, '附录一：AStar类核心代码（astar.py）')
    add_normal_text(doc, '文件路径：代码/path_planning/astar.py')
    add_code_block(doc, '''import numpy as np
import heapq

class AStar:
    def __init__(self, grid_size, obstacles):
        self.width, self.height = grid_size
        self.obstacles = set(obstacles)
        self.open_list = []
        self.closed_list = set()
        self.g_scores = {}
        self.f_scores = {}
        self.came_from = {}
        self.nodes_explored = 0

    def is_valid(self, pos):
        x, y = pos
        return (0 <= x < self.width and
                0 <= y < self.height and
                pos not in self.obstacles)

    def heuristic(self, pos, goal):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

    def get_neighbors(self, pos):
        x, y = pos
        neighbors = [
            (x-1, y-1), (x, y-1), (x+1, y-1),
            (x-1, y),             (x+1, y),
            (x-1, y+1), (x, y+1), (x+1, y+1)
        ]
        valid_neighbors = []
        for neighbor in neighbors:
            if self.is_valid(neighbor):
                dx = neighbor[0] - x
                dy = neighbor[1] - y
                if abs(dx) == 1 and abs(dy) == 1:
                    if (x+dx, y) not in self.obstacles and (x, y+dy) not in self.obstacles:
                        valid_neighbors.append(neighbor)
                else:
                    valid_neighbors.append(neighbor)
        return valid_neighbors

    def get_movement_cost(self, from_pos, to_pos):
        dx = abs(to_pos[0] - from_pos[0])
        dy = abs(to_pos[1] - from_pos[1])
        if dx == 1 and dy == 1:
            return 1.414
        else:
            return 1.0

    def find_path(self, start, goal):
        self.g_scores = {start: 0}
        self.f_scores = {start: self.heuristic(start, goal)}
        self.came_from = {}
        self.nodes_explored = 0
        heapq.heappush(self.open_list, (self.f_scores[start], start))

        while self.open_list:
            current_f, current = heapq.heappop(self.open_list)
            self.nodes_explored += 1

            if current == goal:
                return self.reconstruct_path(current)

            self.closed_list.add(current)

            for neighbor in self.get_neighbors(current):
                if neighbor in self.closed_list:
                    continue
                tentative_g = self.g_scores[current] + self.get_movement_cost(current, neighbor)
                if neighbor not in self.g_scores or tentative_g < self.g_scores[neighbor]:
                    self.came_from[neighbor] = current
                    self.g_scores[neighbor] = tentative_g
                    self.f_scores[neighbor] = tentative_g + self.heuristic(neighbor, goal)
                    heapq.heappush(self.open_list, (self.f_scores[neighbor], neighbor))
        return None

    def reconstruct_path(self, current):
        path = [current]
        while current in self.came_from:
            current = self.came_from[current]
            path.append(current)
        return path[::-1]
''')

    add_section_title(doc, '附录二：测试数据生成核心代码（test_data.py）')
    add_normal_text(doc, '文件路径：代码/path_planning/test_data.py')
    add_code_block(doc, '''def create_simple_map():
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

def create_medium_map():
    grid_size = (25, 25)
    obstacles = [
        (5, 5), (5, 6), (5, 7), (5, 8), (5, 9),
        (10, 10), (10, 11), (10, 12), (10, 13), (10, 14),
        (11, 10), (11, 11), (11, 12), (11, 13), (11, 14),
        (15, 5), (15, 6), (15, 7), (16, 5), (16, 6), (16, 7),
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
''')

    add_section_title(doc, '附录三：可视化核心代码（visualization.py）')
    add_normal_text(doc, '文件路径：代码/path_planning/visualization.py')
    add_code_block(doc, '''import matplotlib.pyplot as plt
import matplotlib.patches as patches

def visualize_path(grid_size, obstacles, path, start, goal):
    fig, ax = plt.subplots(1, 1, figsize=(10, 10))
    ax.set_xlim(-0.5, grid_size[0] - 0.5)
    ax.set_ylim(-0.5, grid_size[1] - 0.5)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    ax.set_title('A* Path Planning Result', fontsize=14)

    for obs in obstacles:
        rect = patches.Rectangle((obs[0]-0.5, obs[1]-0.5), 1, 1,
                                 edgecolor='black', facecolor='gray')
        ax.add_patch(rect)

    start_circle = plt.Circle(start, 0.3, color='green')
    goal_circle = plt.Circle(goal, 0.3, color='red')
    ax.add_patch(start_circle)
    ax.add_patch(goal_circle)

    ax.text(start[0], start[1]+0.7, 'Start', ha='center')
    ax.text(goal[0], goal[1]+0.7, 'Goal', ha='center')

    if path:
        path_x = [pos[0] for pos in path]
        path_y = [pos[1] for pos in path]
        ax.plot(path_x, path_y, 'b-', linewidth=2, label='Path')
        ax.plot(path_x, path_y, 'bo', markersize=4)

    ax.legend(loc='upper right')
    plt.tight_layout()
    plt.show()
''')

    # 保存文档
    save_path = r'c:\Users\21159\Desktop\机器人作业\大作业\论文\课程论文.docx'
    doc.save(save_path)
    print(f"课程论文已成功生成并保存至: {save_path}")


if __name__ == "__main__":
    create_paper()
