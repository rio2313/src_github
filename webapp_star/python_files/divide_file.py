import os
import glob
import random

# 1=train 2=test
list = [1, 2]
w = [4, 1]

# ネットワークディスク上の入力フォルダー
input_folder = r"\\TS5410D7B5\share\01_terashita\Star_annotated\\星の画像のアノテーション-TFRecords-export"
# ネットワークディスク上の出力フォルダー
output_folder = r"\\TS5410D7B5\share\01_terashita\Star_divided"

# 出力フォルダーが存在しない場合は作成
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 分配先フォルダの作成
os.makedirs(output_folder+"\\train")
os.makedirs(output_folder+"\\test")

# 入力フォルダー内のすべての画像を処理
for file_path in glob.glob(os.path.join(input_folder, '*.tfrecord')):
    filename = os.path.basename(file_path)

    output_path = os.path.join(output_folder + "", filename)
    filename.save(output_path)

