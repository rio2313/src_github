from PIL import Image
import os
import glob

def Resize_images(input_path, out_path):
	with Image.open(input_path) as img:
		resized_img = img.resize((320, 320), resample=1)
		resized_img.save(output_path)

# 入力フォルダー
input_folder = r"Z:\\01_terashita\\Tree_Star_images"
# 出力フォルダー
output_folder = r"Z:\\01_terashita\\label"

# 出力フォルダーが存在しない場合は作成
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 入力フォルダー内のすべての画像を処理
for file_path in glob.glob(os.path.join(input_folder, '*.jpg')):
    filename = os.path.basename(file_path)
    output_path = os.path.join(output_folder, f"{filename}")
    # 保存
    Resize_images(file_path, output_path)
