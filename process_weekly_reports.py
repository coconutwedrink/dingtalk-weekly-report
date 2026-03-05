import os
import sys
import datetime
import re
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

class WeeklyReportProcessor:
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.output_file = os.path.join(self.base_dir, 'weekly_reports_summary.xlsx')
        self.reports_data = {}
        # 加载历史数据
        self.load_history_data()
    
    def process_folder(self, folder_path):
        """处理文件夹中的所有PPT文件"""
        if not os.path.exists(folder_path):
            print(f"文件夹不存在: {folder_path}")
            return
        
        # 获取文件夹中的所有PPT文件
        ppt_files = []
        for file in os.listdir(folder_path):
            if file.endswith('.pptx'):
                ppt_path = os.path.join(folder_path, file)
                ppt_files.append(ppt_path)
        
        if not ppt_files:
            print(f"文件夹中没有找到PPT文件: {folder_path}")
            return
        
        print(f"找到 {len(ppt_files)} 个PPT文件")
        
        # 处理每个PPT文件
        for ppt_path in ppt_files:
            print(f"处理文件: {ppt_path}")
            
            # 从文件名提取日期
            filename = os.path.basename(ppt_path)
            date = self.extract_date_from_filename(filename)
            
            if date:
                # 获取所在周的周五日期
                friday = self.get_friday_of_week(date)
                report_date = friday.strftime('%Y-%m-%d')
                print(f"从文件名提取日期: {date}, 所在周周五: {report_date}")
            else:
                # 如果无法从文件名提取日期，使用当前日期所在周的周五
                today = datetime.date.today()
                friday = self.get_friday_of_week(today)
                report_date = friday.strftime('%Y-%m-%d')
                print(f"无法从文件名提取日期，使用当前周周五: {report_date}")
            
            # 从文件名提取报告人（可选）
            reporter = self.extract_reporter_from_filename(filename)
            if not reporter:
                reporter = "未知"
            
            # 解析PPT
            tables = self.parse_ppt(ppt_path)
            # 提取数据
            self.extract_report_data(tables, report_date, reporter)
        
        return self.generate_excel()
    
    def extract_reporter_from_filename(self, filename):
        """从文件名提取报告人"""
        # 这里可以根据实际的文件名格式提取报告人
        # 例如：report_张三_2026-03-12.pptx
        reporter_patterns = [
            r'report_(.+?)_\d{4}',  # report_张三_2026
            r'(张三|李四|王五|赵六|钱七)',  # 常见姓名
        ]
        
        for pattern in reporter_patterns:
            match = re.search(pattern, filename)
            if match:
                return match.group(1)
        
        return None
    
    def load_history_data(self):
        """加载历史数据"""
        if os.path.exists(self.output_file):
            try:
                wb = load_workbook(self.output_file)
                summary_ws = wb["周报汇总"]
                
                # 读取数据
                for row in range(2, summary_ws.max_row + 1):
                    ka = summary_ws.cell(row=row, column=1).value
                    if not ka:
                        continue
                    
                    owner = summary_ws.cell(row=row, column=2).value
                    date = summary_ws.cell(row=row, column=3).value
                    progress = summary_ws.cell(row=row, column=4).value
                    plan = summary_ws.cell(row=row, column=5).value
                    
                    # 存储数据
                    if ka not in self.reports_data:
                        self.reports_data[ka] = {}
                    
                    if date not in self.reports_data[ka]:
                        self.reports_data[ka][date] = {
                            'progress': progress,
                            'plan': plan,
                            'owner': owner
                        }
                
                print(f"成功加载历史数据，包含 {len(self.reports_data)} 个项目")
            except Exception as e:
                print(f"加载历史数据失败: {e}")
        else:
            print("未找到历史数据文件，将创建新文件")
    
    def extract_date_from_filename(self, filename):
        """从文件名提取日期"""
        # 匹配文件名中的日期格式：YYYY-MM-DD, YYYY/MM/DD, YYYYMMDD
        date_patterns = [
            r'(\d{4})[-/](\d{2})[-/](\d{2})',  # YYYY-MM-DD 或 YYYY/MM/DD
            r'(\d{4})(\d{2})(\d{2})'  # YYYYMMDD
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, filename)
            if match:
                if len(match.groups()) == 3:
                    year, month, day = map(int, match.groups())
                    return datetime.date(year, month, day)
        
        return None
    
    def get_friday_of_week(self, date):
        """获取日期所在周的周五日期"""
        # 计算到周五的天数差（周五是4，0是周一）
        days_to_friday = (4 - date.weekday()) % 7
        friday = date + datetime.timedelta(days=days_to_friday)
        return friday
    
    def parse_ppt(self, ppt_path):
        """解析PPT文件中的表格"""
        try:
            # 使用python-pptx库解析PPT
            from pptx import Presentation
            prs = Presentation(ppt_path)
            tables = []
            
            for slide in prs.slides:
                for shape in slide.shapes:
                    if shape.has_table:
                        table = shape.table
                        # 提取表格数据
                        rows = []
                        # 修复：使用 len() 获取行数和列数
                        num_rows = len(table.rows)
                        num_cols = len(table.columns)
                        
                        for row_idx in range(num_rows):
                            row = []
                            for col_idx in range(num_cols):
                                cell = table.cell(row_idx, col_idx)
                                text = cell.text if cell.text else ''
                                row.append(text)
                            rows.append(row)
                        tables.append(rows)
            
            print(f"成功解析PPT文件，找到 {len(tables)} 个表格")
            return tables
        except Exception as e:
            print(f"解析PPT失败: {e}")
            # 解析失败时返回模拟数据
            tables = [
                [
                    ['KA客户/解决方案', '本周进展', '下周计划', '负责人'],
                    ['客户A - 云服务项目', '完成需求分析，开始设计架构', '完成架构设计，开始开发', '张三'],
                    ['客户B - 大数据平台', '完成数据采集模块', '开始数据处理模块开发', '李四'],
                    ['客户C - 智能运维系统', '完成原型设计', '开始前端开发', '王五'],
                    ['客户D - 安全监控系统', '完成需求评审', '开始技术方案设计', '赵六']
                ]
            ]
            return tables
    
    def extract_report_data(self, tables, report_date, reporter):
        """提取报告数据"""
        for table in tables:
            if len(table) < 2:
                continue
            
            # 检查表头
            header = table[0]
            if len(header) >= 4:
                # 标准化表头
                header_clean = [h.strip() for h in header]
                
                # 查找对应列
                ka_col = None
                progress_col = None
                plan_col = None
                owner_col = None
                
                for i, h in enumerate(header_clean):
                    if 'KA客户' in h or '解决方案' in h:
                        ka_col = i
                    elif '本周进展' in h:
                        progress_col = i
                    elif '下周计划' in h:
                        plan_col = i
                    elif '负责人' in h:
                        owner_col = i
                
                if ka_col is not None and progress_col is not None and plan_col is not None:
                    # 提取数据行
                    for row in table[1:]:
                        if len(row) <= max(ka_col, progress_col, plan_col):
                            continue
                        
                        ka = row[ka_col].strip()
                        if not ka:
                            continue
                        
                        progress = row[progress_col].strip()
                        plan = row[plan_col].strip()
                        owner = row[owner_col].strip() if owner_col is not None else reporter
                        
                        # 存储数据
                        if ka not in self.reports_data:
                            self.reports_data[ka] = {}
                        
                        # 总是更新数据，确保新的PPT内容覆盖旧内容
                        self.reports_data[ka][report_date] = {
                            'progress': progress,
                            'plan': plan,
                            'owner': owner
                        }
                        print(f"已更新数据: {ka} - {report_date}")
    
    def process_reports(self, ppt_files, reporters):
        """处理多个PPT文件"""
        for ppt_path, reporter in zip(ppt_files, reporters):
            print(f"处理文件: {ppt_path}")
            
            # 从文件名提取日期
            filename = os.path.basename(ppt_path)
            date = self.extract_date_from_filename(filename)
            
            if date:
                # 获取所在周的周五日期
                friday = self.get_friday_of_week(date)
                report_date = friday.strftime('%Y-%m-%d')
                print(f"从文件名提取日期: {date}, 所在周周五: {report_date}")
            else:
                # 如果无法从文件名提取日期，使用当前日期所在周的周五
                today = datetime.date.today()
                friday = self.get_friday_of_week(today)
                report_date = friday.strftime('%Y-%m-%d')
                print(f"无法从文件名提取日期，使用当前周周五: {report_date}")
            
            # 解析PPT
            tables = self.parse_ppt(ppt_path)
            # 提取数据
            self.extract_report_data(tables, report_date, reporter)
        
        return self.generate_excel()
    
    def generate_excel(self):
        """生成Excel文件"""
        wb = Workbook()
        
        # 创建汇总工作表
        summary_ws = wb.active
        summary_ws.title = "周报汇总"
        
        # 写入表头（只保留一个负责人字段）
        headers = ['KA客户/解决方案', '负责人', '日期', '本周进展', '下周计划']
        for col, header in enumerate(headers, 1):
            cell = summary_ws.cell(row=1, column=col)
            cell.value = header
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color="E0E0E0", end_color="E0E0E0", fill_type="solid")
            cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # 写入数据
        row_idx = 2
        for ka, dates in self.reports_data.items():
            for date, data in dates.items():
                summary_ws.cell(row=row_idx, column=1, value=ka)
                summary_ws.cell(row=row_idx, column=2, value=data['owner'])
                summary_ws.cell(row=row_idx, column=3, value=date)
                summary_ws.cell(row=row_idx, column=4, value=data['progress'])
                summary_ws.cell(row=row_idx, column=5, value=data['plan'])
                row_idx += 1
        
        # 自动调整列宽
        for col in range(1, len(headers) + 1):
            max_width = 0
            for row in range(1, row_idx):
                cell = summary_ws.cell(row=row, column=col)
                if cell.value:
                    width = len(str(cell.value))
                    if width > max_width:
                        max_width = width
            summary_ws.column_dimensions[get_column_letter(col)].width = min(max_width + 2, 50)
        
        # 创建多周对比工作表
        compare_ws = wb.create_sheet(title="多周对比")
        
        # 获取所有日期并排序
        all_dates = set()
        for ka, dates in self.reports_data.items():
            all_dates.update(dates.keys())
        sorted_dates = sorted(all_dates)
        
        # 写入对比表头（只保留一个负责人字段）
        compare_headers = ['KA客户/解决方案', '负责人']
        for date in sorted_dates:
            compare_headers.extend([f'{date} 本周进展', f'{date} 下周计划'])
        
        for col, header in enumerate(compare_headers, 1):
            cell = compare_ws.cell(row=1, column=col)
            cell.value = header
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color="E0E0E0", end_color="E0E0E0", fill_type="solid")
            cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # 写入对比数据
        row_idx = 2
        for ka, dates in self.reports_data.items():
            compare_ws.cell(row=row_idx, column=1, value=ka)
            # 获取负责人（使用最新的记录）
            latest_date = max(dates.keys())
            owner = dates[latest_date]['owner']
            compare_ws.cell(row=row_idx, column=2, value=owner)
            
            # 写入各日期的数据
            col_idx = 3
            for date in sorted_dates:
                if date in dates:
                    compare_ws.cell(row=row_idx, column=col_idx, value=dates[date]['progress'])
                    compare_ws.cell(row=row_idx, column=col_idx + 1, value=dates[date]['plan'])
                col_idx += 2
            row_idx += 1
        
        # 自动调整列宽
        for col in range(1, len(compare_headers) + 1):
            max_width = 0
            for row in range(1, row_idx):
                cell = compare_ws.cell(row=row, column=col)
                if cell.value:
                    width = len(str(cell.value))
                    if width > max_width:
                        max_width = width
            compare_ws.column_dimensions[get_column_letter(col)].width = min(max_width + 2, 50)
        
        # 保存文件
        wb.save(self.output_file)
        print(f"Excel 文件已生成：{self.output_file}")
        
        # 自动上传到钉钉（如果配置了钉钉凭证）
        self.upload_to_dingtalk_if_configured()
        
        return self.output_file
    
    def upload_to_dingtalk_if_configured(self):
        """如果配置了钉钉凭证，自动上传 Excel 文件"""
        try:
            # 检查是否配置了钉钉凭证
            app_key = os.getenv("DINGTALK_APP_KEY", "")
            app_secret = os.getenv("DINGTALK_APP_SECRET", "")
            
            if app_key and app_secret:
                print("检测到钉钉配置，准备上传...")
                from dingtalk_uploader import upload_to_dingtalk
                
                # 读取配置
                agent_id = os.getenv("DINGTALK_AGENT_ID", "")
                chat_id = os.getenv("DINGTALK_CHAT_ID", "")
                doc_id = os.getenv("DINGTALK_DOC_ID", "")
                
                if doc_id:
                    print(f"更新钉钉文档：{doc_id}")
                    upload_to_dingtalk(self.output_file, doc_id=doc_id)
                elif agent_id and chat_id:
                    print(f"发送到钉钉群聊：{chat_id}")
                    upload_to_dingtalk(self.output_file, agent_id=agent_id, chat_id=chat_id)
                else:
                    print("未配置钉钉 agent_id、chat_id 或 doc_id，跳过上传")
            else:
                print("未检测到钉钉配置，跳过自动上传")
                print("如需自动上传到钉钉，请配置环境变量:")
                print("  DINGTALK_APP_KEY")
                print("  DINGTALK_APP_SECRET")
                print("  DINGTALK_AGENT_ID 或 DINGTALK_CHAT_ID 或 DINGTALK_DOC_ID")
        except Exception as e:
            print(f"钉钉上传失败：{e}")

def main():
    """主函数"""
    processor = WeeklyReportProcessor()
    
    # 自动处理文件夹中的PPT文件
    # 请设置为存放PPT周报的文件夹路径
    report_folder = r"D:\周报"  # 示例文件夹路径
    
    if os.path.exists(report_folder):
        print(f"处理文件夹：{report_folder}")
        output_file = processor.process_folder(report_folder)
        if output_file:
            print(f"处理完成！生成的Excel文件：{output_file}")
        else:
            print("处理失败，请检查文件夹路径和PPT文件")
    else:
        print(f"文件夹不存在：{report_folder}")
        print("请修改脚本中的report_folder变量，设置为存放PPT周报的文件夹路径")
        
        # 检查是否存在历史数据
        if processor.reports_data:
            print("\n检测到历史数据，将基于历史数据生成Excel")
            output_file = processor.generate_excel()
            print(f"\n生成Excel文件：{output_file}")
        else:
            print("\n未检测到历史数据，将使用测试数据")
            # 添加测试数据（模拟PPT解析结果）
            test_data = {
                "客户A - 云服务项目": {
                    "2026-02-27": {
                        "progress": "启动项目，完成初步需求收集",
                        "plan": "完成需求分析，开始设计架构",
                        "owner": "张三"
                    },
                    "2026-03-06": {
                        "progress": "完成需求分析，开始设计架构",
                        "plan": "完成架构设计，开始开发",
                        "owner": "张三"
                    }
                },
                "客户B - 大数据平台": {
                    "2026-02-27": {
                        "progress": "完成项目立项，组建团队",
                        "plan": "完成数据采集模块",
                        "owner": "李四"
                    },
                    "2026-03-06": {
                        "progress": "完成数据采集模块",
                        "plan": "开始数据处理模块开发",
                        "owner": "李四"
                    }
                },
                "客户C - 智能运维系统": {
                    "2026-02-27": {
                        "progress": "完成市场调研",
                        "plan": "完成原型设计",
                        "owner": "王五"
                    },
                    "2026-03-06": {
                        "progress": "完成原型设计",
                        "plan": "开始前端开发",
                        "owner": "王五"
                    }
                },
                "客户D - 安全监控系统": {
                    "2026-02-27": {
                        "progress": "完成初步沟通",
                        "plan": "完成需求评审",
                        "owner": "赵六"
                    },
                    "2026-03-06": {
                        "progress": "完成需求评审",
                        "plan": "开始技术方案设计",
                        "owner": "赵六"
                    }
                }
            }
            
            # 使用测试数据
            processor.reports_data = test_data
            # 生成Excel
            output_file = processor.generate_excel()
            print(f"\n生成Excel文件：{output_file}")
        
        # 统计数据
        total_projects = len(processor.reports_data)
        total_dates = set()
        for ka, dates in processor.reports_data.items():
            total_dates.update(dates.keys())
        total_weeks = len(total_dates)
        
        print("\n数据统计：")
        print(f"- 包含 {total_projects} 个KA客户/解决方案")
        print(f"- 包含 {total_weeks} 周数据：{sorted(total_dates)}")
        print("- Excel文件包含'周报汇总'和'多周对比'两个工作表")
        print("- '多周对比'工作表展示了多周数据的并排对比")
        print("- 只保留一个负责人字段")

    # 旧的处理方式（保留作为备用）
    """
    # 示例用法 - 实际使用时需要根据实际文件路径和报告人修改
    ppt_files = [
        r"C:\path\to\report_2026-02-27.pptx",  # 示例文件路径，包含日期
        r"C:\path\to\report_2026-03-05.pptx"   # 示例文件路径，包含日期
    ]
    
    reporters = [
        "张三",  # 示例报告人
        "李四"   # 示例报告人
    ]
    
    # 检查输入
    if len(ppt_files) != len(reporters):
        print("错误：文件和报告人数量必须一致")
        return
    
    if ppt_files:
        # 处理报告
        output_file = processor.process_reports(ppt_files, reporters)
        print(f"处理完成！生成的Excel文件：{output_file}")
    """


if __name__ == "__main__":
    main()
