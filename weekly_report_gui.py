import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import datetime

from process_weekly_reports import WeeklyReportProcessor

class WeeklyReportGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("钉钉周报处理工具")
        self.root.geometry("1100x750")
        self.root.minsize(1000, 700)
        
        # 创建处理器实例
        self.processor = WeeklyReportProcessor()
        
        # 变量
        self.folder_path = tk.StringVar()
        self.selected_files = []
        
        # 钉钉配置变量
        self.dingtalk_enabled = tk.BooleanVar(value=False)
        self.upload_mode = tk.StringVar(value="doc")
        self.app_key = tk.StringVar()
        self.app_secret = tk.StringVar()
        self.agent_id = tk.StringVar()
        self.chat_id = tk.StringVar()
        self.doc_id = tk.StringVar()
        
        # 加载保存的配置
        self.load_config()
        
        # 创建界面
        self.create_widgets()
    
    def load_config(self):
        """加载保存的配置"""
        config_file = "dingtalk_config.txt"
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        if '=' in line:
                            key, value = line.strip().split('=', 1)
                            if key == 'app_key':
                                self.app_key.set(value)
                            elif key == 'app_secret':
                                self.app_secret.set(value)
                            elif key == 'agent_id':
                                self.agent_id.set(value)
                            elif key == 'chat_id':
                                self.chat_id.set(value)
                            elif key == 'doc_id':
                                self.doc_id.set(value)
                            elif key == 'enabled':
                                self.dingtalk_enabled.set(value == 'True')
                            elif key == 'upload_mode':
                                self.upload_mode.set(value)
            except Exception as e:
                print(f"加载配置失败：{e}")
    
    def save_config(self):
        """保存配置"""
        config_file = "dingtalk_config.txt"
        try:
            with open(config_file, 'w', encoding='utf-8') as f:
                f.write(f"app_key={self.app_key.get()}\n")
                f.write(f"app_secret={self.app_secret.get()}\n")
                f.write(f"agent_id={self.agent_id.get()}\n")
                f.write(f"chat_id={self.chat_id.get()}\n")
                f.write(f"doc_id={self.doc_id.get()}\n")
                f.write(f"enabled={self.dingtalk_enabled.get()}\n")
                f.write(f"upload_mode={self.upload_mode.get()}\n")
            print("配置已保存")
            messagebox.showinfo("成功", "配置已保存！")
        except Exception as e:
            print(f"保存配置失败：{e}")
            messagebox.showerror("错误", f"保存配置失败：{e}")
    
    def create_widgets(self):
        """创建界面组件"""
        # 主框架 - 使用 Canvas 实现滚动
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # 创建 Canvas 和滚动条
        self.canvas = tk.Canvas(main_container, highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)
        
        # 配置滚动区域
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        # 在 Canvas 中创建窗口
        self.canvas_window = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        
        # 配置 Canvas
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # 布局
        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        
        # 绑定事件
        self.canvas.bind("<Configure>", self.on_canvas_configure)
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)
        
        # 创建内容
        self.create_content()
    
    def on_canvas_configure(self, event):
        """当 Canvas 大小改变时，调整内部框架的宽度"""
        self.canvas.itemconfig(self.canvas_window, width=event.width)
    
    def on_mousewheel(self, event):
        """处理鼠标滚轮事件"""
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def create_content(self):
        """创建界面内容"""
        # 主内容框架
        main_frame = ttk.Frame(self.scrollable_frame, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 配置样式
        self.setup_styles()
        
        # 标题
        title_frame = ttk.Frame(main_frame)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(title_frame, text="钉钉周报处理工具", 
                               font=('Microsoft YaHei UI', 20, 'bold'))
        title_label.pack()
        
        subtitle_label = ttk.Label(title_frame, text="智能 · 高效 · 自动化", 
                                  font=('Microsoft YaHei UI', 11), foreground='#64748b')
        subtitle_label.pack(pady=(5, 0))
        
        # === 第一行：文件夹选择 + 钉钉配置（左右布局） ===
        row1_frame = ttk.Frame(main_frame)
        row1_frame.pack(fill=tk.X, pady=(0, 15))
        row1_frame.columnconfigure(0, weight=1)
        row1_frame.columnconfigure(1, weight=1)
        
        # 左侧：文件夹选择
        folder_frame = ttk.LabelFrame(row1_frame, text="📁 周报文件夹", padding="15")
        folder_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        ttk.Label(folder_frame, text="文件夹路径：", font=('Microsoft YaHei UI', 10)).pack(anchor=tk.W)
        
        path_frame = ttk.Frame(folder_frame)
        path_frame.pack(fill=tk.X, pady=(5, 0))
        
        ttk.Entry(path_frame, textvariable=self.folder_path, font=('Microsoft YaHei UI', 10)).pack(
            side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        ttk.Button(path_frame, text="浏览...", command=self.browse_folder, width=10).pack(side=tk.RIGHT)
        
        ttk.Label(folder_frame, text="提示：选择包含 PPT 周报文件的文件夹", 
                 font=('Microsoft YaHei UI', 9), foreground='#64748b').pack(anchor=tk.W, pady=(10, 0))
        
        # 右侧：钉钉配置
        dingtalk_frame = ttk.LabelFrame(row1_frame, text="🔗 钉钉自动上传", padding="15")
        dingtalk_frame.grid(row=0, column=1, sticky="nsew")
        
        # 启用开关
        enable_frame = ttk.Frame(dingtalk_frame)
        enable_frame.pack(fill=tk.X)
        
        ttk.Checkbutton(enable_frame, text="启用钉钉自动上传", 
                       variable=self.dingtalk_enabled).pack(side=tk.LEFT)
        
        # 配置区域
        config_frame = ttk.Frame(dingtalk_frame)
        config_frame.pack(fill=tk.X, pady=(10, 0))
        
        # 上传模式
        ttk.Label(config_frame, text="上传模式：", font=('Microsoft YaHei UI', 10)).pack(anchor=tk.W)
        mode_frame = ttk.Frame(config_frame)
        mode_frame.pack(fill=tk.X, pady=5)
        
        ttk.Radiobutton(mode_frame, text="更新钉钉文档", variable=self.upload_mode, 
                       value="doc", command=self.on_mode_change).pack(side=tk.LEFT, padx=(0, 20))
        ttk.Radiobutton(mode_frame, text="发送到群聊", variable=self.upload_mode, 
                       value="chat", command=self.on_mode_change).pack(side=tk.LEFT)
        
        # 凭证配置
        ttk.Label(config_frame, text="AppKey：", font=('Microsoft YaHei UI', 10)).pack(anchor=tk.W, pady=(10, 0))
        ttk.Entry(config_frame, textvariable=self.app_key, font=('Microsoft YaHei UI', 10), show="•").pack(
            fill=tk.X, pady=2)
        
        ttk.Label(config_frame, text="AppSecret：", font=('Microsoft YaHei UI', 10)).pack(anchor=tk.W, pady=(5, 0))
        ttk.Entry(config_frame, textvariable=self.app_secret, font=('Microsoft YaHei UI', 10), show="•").pack(
            fill=tk.X, pady=2)
        
        # 文档 ID（默认显示）
        self.doc_frame = ttk.Frame(config_frame)
        self.doc_frame.pack(fill=tk.X, pady=(5, 0))
        
        ttk.Label(self.doc_frame, text="文档 ID：", font=('Microsoft YaHei UI', 10)).pack(anchor=tk.W)
        ttk.Entry(self.doc_frame, textvariable=self.doc_id, font=('Microsoft YaHei UI', 10)).pack(
            fill=tk.X, pady=2)
        
        # 群聊配置（默认隐藏）
        self.chat_frame = ttk.Frame(config_frame)
        # 初始不 pack
        
        ttk.Label(self.chat_frame, text="AgentID：", font=('Microsoft YaHei UI', 10)).pack(anchor=tk.W)
        ttk.Entry(self.chat_frame, textvariable=self.agent_id, font=('Microsoft YaHei UI', 10)).pack(
            fill=tk.X, pady=2)
        
        ttk.Label(self.chat_frame, text="ChatID：", font=('Microsoft YaHei UI', 10)).pack(anchor=tk.W, pady=(5, 0))
        ttk.Entry(self.chat_frame, textvariable=self.chat_id, font=('Microsoft YaHei UI', 10)).pack(
            fill=tk.X, pady=2)
        
        # 保存按钮
        btn_frame = ttk.Frame(config_frame)
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(btn_frame, text="保存配置", command=self.save_config, width=12).pack(side=tk.RIGHT)
        ttk.Button(btn_frame, text="如何获取？", command=self.show_help, width=10).pack(side=tk.RIGHT, padx=(0, 10))
        
        # 初始化显示状态
        self.on_mode_change()
        
        # === 第二行：文件上传 ===
        row2_frame = ttk.Frame(main_frame)
        row2_frame.pack(fill=tk.X, pady=(0, 15))
        
        file_frame = ttk.LabelFrame(row2_frame, text="📄 PPT 文件上传", padding="15")
        file_frame.pack(fill=tk.X)
        
        ttk.Label(file_frame, text="已选择文件：", font=('Microsoft YaHei UI', 10)).pack(anchor=tk.W)
        
        # 文件列表框
        list_frame = ttk.Frame(file_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        
        file_scrollbar = ttk.Scrollbar(list_frame)
        file_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.file_listbox = tk.Listbox(list_frame, height=5, font=('Microsoft YaHei UI', 10),
                                       yscrollcommand=file_scrollbar.set)
        self.file_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        file_scrollbar.config(command=self.file_listbox.yview)
        
        # 文件操作按钮
        file_btn_frame = ttk.Frame(file_frame)
        file_btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(file_btn_frame, text="添加文件", command=self.add_files, width=12).pack(side=tk.LEFT)
        ttk.Button(file_btn_frame, text="清空列表", command=self.clear_files, width=12).pack(side=tk.LEFT, padx=(10, 0))
        
        self.file_count_label = ttk.Label(file_btn_frame, text="已选择 0 个文件", 
                                         font=('Microsoft YaHei UI', 9), foreground='#64748b')
        self.file_count_label.pack(side=tk.RIGHT)
        
        # === 第三行：操作按钮 ===
        row3_frame = ttk.Frame(main_frame)
        row3_frame.pack(fill=tk.X, pady=(0, 15))
        
        # 使用统一的按钮样式
        btn_container = ttk.Frame(row3_frame)
        btn_container.pack(fill=tk.X)
        
        ttk.Button(btn_container, text="🚀 处理文件夹", command=self.process_folder, 
                  width=18).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_container, text="📄 处理选中文件", command=self.process_selected_files, 
                  width=18).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_container, text="📊 查看历史数据", command=self.show_history, 
                  width=18).pack(side=tk.LEFT)
        
        # === 第四行：进度条 ===
        row4_frame = ttk.Frame(main_frame)
        row4_frame.pack(fill=tk.X, pady=(0, 15))
        
        progress_frame = ttk.LabelFrame(row4_frame, text="📈 处理进度", padding="15")
        progress_frame.pack(fill=tk.X)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100, mode='determinate')
        self.progress_bar.pack(fill=tk.X)
        
        self.progress_label = ttk.Label(progress_frame, text="就绪", 
                                       font=('Microsoft YaHei UI', 10), foreground='#64748b')
        self.progress_label.pack(anchor=tk.W, pady=(5, 0))
        
        # === 第五行：日志区域 ===
        row5_frame = ttk.Frame(main_frame)
        row5_frame.pack(fill=tk.BOTH, expand=True)
        
        log_frame = ttk.LabelFrame(row5_frame, text="📝 处理日志", padding="15")
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        # 日志文本框
        log_scrollbar = ttk.Scrollbar(log_frame)
        log_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.log_text = tk.Text(log_frame, height=10, wrap=tk.WORD, 
                               font=('Consolas', 9), bg='#2d3748', fg='#e2e8f0',
                               yscrollcommand=log_scrollbar.set)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        log_scrollbar.config(command=self.log_text.yview)
        
        # 状态栏
        status_frame = ttk.Frame(main_frame)
        status_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.status_var = tk.StringVar(value="✓ 就绪")
        ttk.Label(status_frame, textvariable=self.status_var, 
                 font=('Microsoft YaHei UI', 10, 'bold'), foreground='#48bb78').pack(anchor=tk.W)
    
    def setup_styles(self):
        """设置样式"""
        style = ttk.Style()
        
        # 使用默认主题
        style.theme_use('clam')
        
        # 配置 LabelFrame 样式
        style.configure('TLabelframe', background='#ffffff')
        style.configure('TLabelframe.Label', font=('Microsoft YaHei UI', 11, 'bold'), 
                       foreground='#2d3748')
        
        # 配置按钮样式
        style.configure('TButton', font=('Microsoft YaHei UI', 10), padding=8)
        
        # 配置进度条
        style.configure('TProgressbar', background='#4299e1', troughcolor='#e2e8f0')
    
    def on_mode_change(self):
        """上传模式切换"""
        # 隐藏所有配置
        self.doc_frame.pack_forget()
        self.chat_frame.pack_forget()
        
        # 根据模式显示对应配置
        if self.upload_mode.get() == "doc":
            self.doc_frame.pack(fill=tk.X, pady=(5, 0))
        else:
            self.chat_frame.pack(fill=tk.X, pady=(5, 0))
    
    def show_help(self):
        """显示帮助"""
        help_text = """
钉钉配置帮助

1. 创建钉钉应用
   访问：https://open-dev.dingtalk.com/
   创建企业内部开发应用

2. 获取凭证
   AppKey 和 AppSecret：应用详情 → 凭证与基础信息
   AgentId：开发管理 → 机器人

3. 获取文档 ID
   钉钉文档 URL 中的 ID 部分
   格式：https://www.yuque.com/docs/share/{doc_id}

4. 获取群聊 ID
   群聊信息中查看
   或使用 API 查询

详细指南请查看：钉钉自动更新指南.md
        """
        messagebox.showinfo("钉钉配置帮助", help_text)
    
    def browse_folder(self):
        """浏览文件夹"""
        folder = filedialog.askdirectory(title="选择周报文件夹")
        if folder:
            self.folder_path.set(folder)
            self.log(f"已选择文件夹：{folder}")
    
    def add_files(self):
        """添加文件"""
        files = filedialog.askopenfilenames(
            title="选择 PPT 文件",
            filetypes=[("PowerPoint 文件", "*.pptx"), ("所有文件", "*.*")]
        )
        if files:
            for file in files:
                if file not in self.selected_files:
                    self.selected_files.append(file)
                    self.file_listbox.insert(tk.END, os.path.basename(file))
            self.file_count_label.config(text=f"已选择 {len(self.selected_files)} 个文件")
            self.log(f"已添加 {len(files)} 个文件")
    
    def clear_files(self):
        """清空文件列表"""
        self.selected_files = []
        self.file_listbox.delete(0, tk.END)
        self.file_count_label.config(text="已选择 0 个文件")
        self.log("已清空文件列表")
    
    def process_folder(self):
        """处理文件夹"""
        folder = self.folder_path.get()
        if not folder:
            messagebox.showwarning("警告", "请先选择文件夹")
            return
        
        if not os.path.exists(folder):
            messagebox.showerror("错误", "文件夹不存在")
            return
        
        self.start_processing()
        threading.Thread(target=self._process_folder_thread, args=(folder,), daemon=True).start()
    
    def process_selected_files(self):
        """处理选中文件"""
        if not self.selected_files:
            messagebox.showwarning("警告", "请先添加文件")
            return
        
        self.start_processing()
        threading.Thread(target=self._process_files_thread, args=(self.selected_files,), daemon=True).start()
    
    def show_history(self):
        """显示历史数据"""
        if not self.processor.reports_data:
            messagebox.showinfo("信息", "暂无历史数据")
            return
        
        # 统计数据
        total_projects = len(self.processor.reports_data)
        total_dates = set()
        for ka, dates in self.processor.reports_data.items():
            total_dates.update(dates.keys())
        total_weeks = len(total_dates)
        
        # 显示信息
        info = f"历史数据统计\n\n"
        info += f"包含 {total_projects} 个 KA 客户/解决方案\n"
        info += f"包含 {total_weeks} 周数据\n"
        info += f"\n最近日期：{sorted(total_dates)[-1] if total_dates else '无'}\n"
        info += f"\n数据已保存到 weekly_reports_summary.xlsx"
        
        messagebox.showinfo("历史数据", info)
    
    def start_processing(self):
        """开始处理"""
        self.status_var.set("⏳ 处理中...")
        self.progress_var.set(0)
        self.progress_label.config(text="开始处理...")
        self.log("=" * 50)
    
    def _process_folder_thread(self, folder):
        """处理文件夹线程"""
        try:
            self.log(f"处理文件夹：{folder}")
            self.progress_var.set(20)
            self.progress_label.config(text="正在扫描 PPT 文件...")
            
            # 设置环境变量（如果启用了钉钉上传）
            if self.dingtalk_enabled.get():
                os.environ["DINGTALK_APP_KEY"] = self.app_key.get()
                os.environ["DINGTALK_APP_SECRET"] = self.app_secret.get()
                os.environ["DINGTALK_AGENT_ID"] = self.agent_id.get()
                os.environ["DINGTALK_CHAT_ID"] = self.chat_id.get()
                os.environ["DINGTALK_DOC_ID"] = self.doc_id.get()
                self.log("已配置钉钉上传参数")
            
            output_file = self.processor.process_folder(folder)
            
            self.progress_var.set(100)
            
            if output_file:
                self.log(f"✓ 处理完成！生成的 Excel 文件：{output_file}")
                self.progress_label.config(text="✓ 处理完成")
                self.status_var.set("✓ 处理完成")
                
                if self.dingtalk_enabled.get():
                    self.log("正在上传到钉钉...")
                
                # 在主线程中显示消息
                self.root.after(0, lambda: messagebox.showinfo("成功", 
                    f"处理完成！\n\n生成的 Excel 文件：{output_file}\n\n文件已自动保存到当前目录。"))
            else:
                self.log("✗ 处理失败，请检查文件夹路径和 PPT 文件")
                self.progress_label.config(text="✗ 处理失败")
                self.status_var.set("✗ 处理失败")
                self.root.after(0, lambda: messagebox.showerror("错误", 
                    "处理失败，请检查文件夹路径和 PPT 文件"))
        except Exception as e:
            self.log(f"✗ 处理错误：{e}")
            self.progress_label.config(text="✗ 发生错误")
            self.status_var.set("✗ 发生错误")
            self.root.after(0, lambda: messagebox.showerror("错误", f"处理错误：{e}"))
    
    def _process_files_thread(self, files):
        """处理文件线程"""
        try:
            self.log(f"处理 {len(files)} 个文件")
            self.progress_var.set(20)
            self.progress_label.config(text="正在解析 PPT 文件...")
            
            # 设置环境变量（如果启用了钉钉上传）
            if self.dingtalk_enabled.get():
                os.environ["DINGTALK_APP_KEY"] = self.app_key.get()
                os.environ["DINGTALK_APP_SECRET"] = self.app_secret.get()
                os.environ["DINGTALK_AGENT_ID"] = self.agent_id.get()
                os.environ["DINGTALK_CHAT_ID"] = self.chat_id.get()
                os.environ["DINGTALK_DOC_ID"] = self.doc_id.get()
                self.log("已配置钉钉上传参数")
            
            # 处理每个文件
            for i, file in enumerate(files):
                self.log(f"处理文件：{os.path.basename(file)}")
                
                # 从文件名提取日期
                filename = os.path.basename(file)
                date = self.processor.extract_date_from_filename(filename)
                
                if date:
                    friday = self.processor.get_friday_of_week(date)
                    report_date = friday.strftime('%Y-%m-%d')
                    self.log(f"  日期：{report_date}")
                else:
                    today = datetime.date.today()
                    friday = self.processor.get_friday_of_week(today)
                    report_date = friday.strftime('%Y-%m-%d')
                    self.log(f"  使用当前周周五：{report_date}")
                
                # 从文件名提取报告人
                reporter = self.processor.extract_reporter_from_filename(filename)
                if not reporter:
                    reporter = "未知"
                
                # 解析 PPT
                tables = self.processor.parse_ppt(file)
                self.processor.extract_report_data(tables, report_date, reporter)
                
                # 更新进度
                progress = 20 + (i + 1) * 60 / len(files)
                self.progress_var.set(progress)
                self.progress_label.config(text=f"正在处理 {i+1}/{len(files)}...")
            
            # 生成 Excel
            self.log("正在生成 Excel 文件...")
            output_file = self.processor.generate_excel()
            self.progress_var.set(100)
            
            self.log(f"✓ 处理完成！生成的 Excel 文件：{output_file}")
            self.progress_label.config(text="✓ 处理完成")
            self.status_var.set("✓ 处理完成")
            
            if self.dingtalk_enabled.get():
                self.log("正在上传到钉钉...")
            
            self.root.after(0, lambda: messagebox.showinfo("成功", 
                f"处理完成！\n\n生成的 Excel 文件：{output_file}\n\n文件已自动保存到当前目录。"))
        except Exception as e:
            self.log(f"✗ 处理错误：{e}")
            self.progress_label.config(text="✗ 发生错误")
            self.status_var.set("✗ 发生错误")
            self.root.after(0, lambda: messagebox.showerror("错误", f"处理错误：{e}"))
    
    def log(self, message):
        """添加日志"""
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)


def main():
    """主函数"""
    root = tk.Tk()
    app = WeeklyReportGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
