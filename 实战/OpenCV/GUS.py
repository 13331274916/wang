import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.filedialog import askopenfilename, asksaveasfilename
from PIL import Image, ImageTk
import numpy as np


class ImageProcessor:
    def __init__(self, root):
        # 主窗口设置
        self.root = root
        self.root.title("图像处理技术")
        self.root.geometry("800x600")
        self.root.resizable(False, False)

        # 初始化变量
        self.original_image = None  # 原始图像
        self.processed_image = None  # 处理后的图像
        self.display_width = 780
        self.display_height = 500

        # 创建界面组件
        self.create_widgets()

    def create_widgets(self):
        # 创建菜单栏
        self.create_menu_bar()

        # 图片显示区域
        self.image_frame = ttk.Frame(self.root, width=self.display_width, height=self.display_height)
        self.image_frame.pack(pady=10)

        self.image_label = ttk.Label(self.image_frame)
        self.image_label.pack()

        # 状态栏
        self.status_bar = ttk.Label(self.root, text="就绪", anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def create_menu_bar(self):
        self.menu_bar = tk.Menu(self.root)

        # 文件菜单
        self.file_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.file_menu.add_command(label="打开图片", command=self.open_image, accelerator="Ctrl+O")
        self.file_menu.add_command(label="保存图片", command=self.save_image, accelerator="Ctrl+S")
        self.file_menu.add_separator()
        self.file_menu.add_command(label="退出", command=self.root.quit, accelerator="Ctrl+Q")
        self.menu_bar.add_cascade(label="文件", menu=self.file_menu)

        # 处理菜单
        self.process_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.process_menu.add_command(label="二值化", command=self.show_threshold_dialog)
        self.menu_bar.add_cascade(label="处理", menu=self.process_menu)

        # 帮助菜单
        self.help_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.help_menu.add_command(label="关于", command=self.show_about)
        self.help_menu.add_command(label="帮助", command=self.show_help)
        self.menu_bar.add_cascade(label="帮助", menu=self.help_menu)

        # 设置快捷键
        self.root.bind("<Control-o>", lambda e: self.open_image())
        self.root.bind("<Control-s>", lambda e: self.save_image())
        self.root.bind("<Control-q>", lambda e: self.root.quit())

        self.root.config(menu=self.menu_bar)

    def open_image(self):
        """改进的图像打开方法，增加PIL作为备选读取方式"""
        try:
            file_path = filedialog.askopenfilename(
                filetypes=self.supported_filetypes['image'],
                title="选择图像"
            )

            if not file_path:
                return

            # 检查文件是否存在
            if not os.path.exists(file_path):
                messagebox.showerror("错误", f"文件不存在: {file_path}")
                return

            # 检查是否为文件
            if not os.path.isfile(file_path):
                messagebox.showerror("错误", f"不是有效的文件: {file_path}")
                return

            # 尝试用OpenCV读取
            self.original_image = cv2.imread(file_path)

            # 如果OpenCV读取失败，尝试用PIL读取并转换
            if self.original_image is None:
                try:
                    from PIL import Image
                    # 用PIL读取
                    pil_img = Image.open(file_path)
                    # 转换为OpenCV格式（RGB→BGR）
                    self.original_image = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
                    messagebox.showinfo("提示", "文件格式特殊，已通过PIL兼容模式打开")
                except Exception as e:
                    messagebox.showerror("错误",
                                         f"OpenCV和PIL均无法读取该文件:\n{file_path}\n{str(e)}")
                    return

            self.processed_image = self.original_image.copy()
            self.image_path = file_path
            self.display_image()
            self.status_bar.config(text=f"已打开图像: {os.path.basename(file_path)}")

        except Exception as e:
            messagebox.showerror("错误", f"打开图像失败: {str(e)}")

    def display_image(self, image):
        """在界面上显示图片"""
        # 调整图片大小以适应显示区域
        resized_image = image.resize(
            (self.display_width, self.display_height),
            Image.LANCZOS  # 更高效的缩放算法
        )

        # 转换为Tkinter可用的格式
        tk_image = ImageTk.PhotoImage(resized_image)

        # 显示图片
        self.image_label.config(image=tk_image)
        self.image_label.image = tk_image  # 保持引用，防止被垃圾回收

    def show_threshold_dialog(self):
        """显示二值化处理对话框"""
        if self.original_image is None:
            messagebox.showinfo("提示", "请先打开一张图片")
            return

        # 创建对话框
        self.threshold_dialog = tk.Toplevel(self.root)
        self.threshold_dialog.title("二值化处理")
        self.threshold_dialog.geometry("400x200")
        self.threshold_dialog.resizable(False, False)
        self.threshold_dialog.transient(self.root)  # 设置为主窗口的子窗口
        self.threshold_dialog.grab_set()  # 模态窗口

        # 阈值设置
        ttk.Label(self.threshold_dialog, text="阈值:").grid(row=0, column=0, padx=10, pady=20, sticky=tk.E)

        self.threshold_value = tk.IntVar(value=127)
        threshold_entry = ttk.Scale(
            self.threshold_dialog,
            from_=0,
            to=255,
            variable=self.threshold_value,
            orient=tk.HORIZONTAL,
            length=200
        )
        threshold_entry.grid(row=0, column=1, padx=10, pady=20)

        self.threshold_label = ttk.Label(self.threshold_dialog, text=str(self.threshold_value.get()))
        self.threshold_label.grid(row=0, column=2, padx=10, pady=20)

        # 当滑块值变化时更新标签
        def update_threshold_label(event):
            self.threshold_label.config(text=str(self.threshold_value.get()))

        threshold_entry.bind("<Motion>", update_threshold_label)

        # 二值化方式选择
        self.threshold_mode = tk.IntVar(value=1)

        mode_frame = ttk.LabelFrame(self.threshold_dialog, text="二值化方式")
        mode_frame.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky=tk.W + tk.E)

        ttk.Radiobutton(
            mode_frame,
            text="阈值以下为白色",
            variable=self.threshold_mode,
            value=1
        ).pack(side=tk.LEFT, padx=20)

        ttk.Radiobutton(
            mode_frame,
            text="阈值以上为白色",
            variable=self.threshold_mode,
            value=2
        ).pack(side=tk.LEFT, padx=20)

        # 按钮
        button_frame = ttk.Frame(self.threshold_dialog)
        button_frame.grid(row=2, column=0, columnspan=3, pady=10)

        ttk.Button(
            button_frame,
            text="应用",
            command=self.apply_threshold
        ).pack(side=tk.LEFT, padx=20)

        ttk.Button(
            button_frame,
            text="取消",
            command=self.threshold_dialog.destroy
        ).pack(side=tk.LEFT, padx=20)

    def apply_threshold(self):
        """应用二值化处理"""
        if self.original_image is None:
            return

        try:
            # 将图片转换为灰度图
            gray_image = self.original_image.convert("L")
            img_array = np.array(gray_image)

            threshold = self.threshold_value.get()
            mode = self.threshold_mode.get()

            # 使用NumPy进行高效的二值化处理（替代嵌套循环）
            if mode == 1:
                # 阈值以下为白色
                img_array = np.where(img_array < threshold, 255, 0)
            else:
                # 阈值以上为白色
                img_array = np.where(img_array > threshold, 255, 0)

            # 转换回Image对象
            self.processed_image = Image.fromarray(img_array.astype(np.uint8))

            # 显示处理后的图片
            self.display_image(self.processed_image)

            # 关闭对话框
            self.threshold_dialog.destroy()

            # 更新状态栏
            self.status_bar.config(text=f"已应用二值化处理，阈值: {threshold}")

        except Exception as e:
            messagebox.showerror("错误", f"二值化处理失败: {str(e)}")

    def save_image(self):
        """保存处理后的图片"""
        if self.processed_image is None:
            messagebox.showinfo("提示", "没有可保存的图片")
            return

        try:
            filename = asksaveasfilename(
                defaultextension=".png",
                filetypes=[
                    ("PNG文件", "*.png"),
                    ("JPEG文件", "*.jpg;*.jpeg"),
                    ("BMP文件", "*.bmp"),
                    ("所有文件", "*.*")
                ],
                initialdir="."
            )

            if not filename:
                return

            # 保存图片
            self.processed_image.save(filename)

            # 更新状态栏
            self.status_bar.config(text=f"已保存: {filename}")

        except Exception as e:
            messagebox.showerror("错误", f"保存图片失败: {str(e)}")
            self.status_bar.config(text="保存图片失败")

    def show_about(self):
        """显示关于对话框"""
        messagebox.showinfo(
            "关于",
            "图像处理程序 v1.0\n\n一个简单的图片二值化处理工具"
        )

    def show_help(self):
        """显示帮助信息"""
        messagebox.showinfo(
            "帮助",
            "1. 点击'文件'->'打开图片'选择要处理的图片\n"
            "2. 点击'处理'->'二值化'进行二值化处理\n"
            "3. 处理完成后可通过'文件'->'保存图片'保存结果"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = ImageProcessor(root)
    root.mainloop()
