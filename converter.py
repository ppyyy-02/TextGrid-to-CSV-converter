import os
import textgrid
import csv


# --- 你需要修改的部分 ---
# 1. 输入文件夹：包含所有 TextGrid 文件的文件夹路径
input_folder_path = '/Users/panyue/Downloads/301' 
# 2. 输出文件夹：存放最终的那个CSV文件的文件夹
output_folder_path = '/Users/panyue/Downloads/301' 
# 3. 输出文件名：整合后的大CSV文件的名字
output_csv_filename = 'combined_results.csv'
# 4. 你想导出的层的索引号列表 (例如 [0, 2] 表示导出第1层和第3层)
tier_indices_to_export = [0, 1] 
# -----------------------


# 确保输出文件夹存在
os.makedirs(output_folder_path, exist_ok=True)
# 构建最终输出文件的完整路径
combined_csv_path = os.path.join(output_folder_path, output_csv_filename)
try:
    all_files = os.listdir(input_folder_path)
except FileNotFoundError:
    print(f"错误：找不到输入的文件夹路径 '{input_folder_path}'")
    print("请检查你的路径设置是否正确。")
    exit()


# --- 把文件操作移到循环外部 ---
# 'w' (write) 模式会创建并打开一个新文件。如果文件已存在，会覆盖它。
with open(combined_csv_path, 'w', newline='', encoding='utf-8') as csvfile:
    # 创建写入器
    writer = csv.writer(csvfile)
    # 写入一次表头
    writer.writerow(['source_file', 'tier_name', 'start_time', 'end_time', 'duration', 'label'])

    # --- 开始遍历所有 TextGrid 文件 ---
    for filename in all_files:
        if filename.lower().endswith(".textgrid"):
            input_file_path = os.path.join(input_folder_path, filename)
            print(f"正在处理: {filename} ...")
            
            try:
                tg = textgrid.TextGrid.fromFile(input_file_path)
                
                # 遍历你指定的每一个层的索引
                for tier_index in tier_indices_to_export:
                    if not (0 <= tier_index < len(tg.tiers)):
                        print(f"  -> 警告: 文件 '{filename}' 中没有索引为 {tier_index} 的层。已跳过该层。")
                        continue

                    tier_to_export = tg.tiers[tier_index]
                    
                    # 遍历该层中的所有 interval 并将数据追加写入到同一个CSV文件中
                    for interval in tier_to_export:
                        if interval.mark.strip():
                            start_time = interval.minTime
                            end_time = interval.maxTime
                            duration = end_time - start_time
                            
                            # 在写入时，第一个数据是原始文件名
                            writer.writerow([filename, tier_to_export.name, start_time, end_time, duration, interval.mark])

            except Exception as e:
                print(f"  -> 错误: 处理文件 '{filename}' 时发生错误: {e}。已跳过。")

print(f"\n所有文件处理完毕！数据已全部整合到: {combined_csv_path}")