import cv2
import os
from tkinter import Tk, filedialog, messagebox
from PIL import Image
import numpy as np


def select_and_load_image():
    # 创建临时Tk窗口（用于文件选择对话框）
    root = Tk()
    root.withdraw()  # 隐藏主窗口

    # 打开文件选择对话框
    file_path = filedialog.askopenfilename(
        title="选择图像文件",
        filetypes=[
            ("图像文件", "*.bmp;*.jpg;*.jpeg;*.png;*.tif;*.tiff"),
            ("BMP文件", "*.bmp"),
            ("所有文件", "*.*")
        ]
    )

    if not file_path:
        messagebox.showinfo("提示", "未选择文件")
        return None

    # 验证文件
    if not os.path.exists(file_path):
        messagebox.showerror("错误", f"文件不存在: {file_path}")
        return None

    if not os.path.isfile(file_path):
        messagebox.showerror("错误", f"不是有效文件: {file_path}")
        return None

    # 尝试用OpenCV读取
    img = cv2.imread(file_path)

    # 如果OpenCV失败，尝试用PIL读取
    if img is None:
        try:
            pil_img = Image.open(file_path)
            img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
            messagebox.showinfo("成功", f"通过PIL兼容模式打开: {os.path.basename(file_path)}")
        except Exception as e:
            messagebox.showerror("错误", f"无法读取文件: {str(e)}")
            return None

    messagebox.showinfo("成功", f"已成功打开: {os.path.basename(file_path)}")
    return img, file_path


# 使用示例
if __name__ == "__main__":
    image, path = select_and_load_image()
    if image is not None:
        # 显示图像
        cv2.imshow("图像预览", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
