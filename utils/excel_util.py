import os
from openpyxl import load_workbook


def get_user_data():
    """使用 openpyxl 读取 Excel，不依赖 pandas/numpy"""
    # 获取项目根目录（utils 的父目录）
    base_dir = os.path.dirname(os.path.dirname(__file__))
    excel_path = os.path.join(base_dir, 'data', '工作簿1.xlsx')

    if not os.path.exists(excel_path):
        print(f"错误：Excel 文件不存在 {excel_path}")
        return []

    wb = load_workbook(excel_path)
    ws = wb.active

    data = []
    # 假设第一行是表头（id, expected_name），从第二行开始读取数据
    for row in ws.iter_rows(min_row=2, values_only=True):
        user_id = row[0]  # 第一列：id
        expected_name = row[1]  # 第二列：expected_name
        if user_id is not None:  # 跳过空行
            data.append((user_id, expected_name))
    return data