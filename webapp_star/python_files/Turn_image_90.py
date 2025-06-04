from PIL import Image
import os
import glob

def rotate_image(input_path, output_path):
    with Image.open(input_path) as img:
        rotated_img = img.rotate(-90, expand=True)
        rotated_img.save(output_path)

# ネットワークディスク上の入力フォルダー
input_folder = r"Z:\\01_terashita\\ht_rotated_img"
# ネットワークディスク上の出力フォルダー
output_folder = r"Z:\\01_terashita\\img"

# 出力フォルダーが存在しない場合は作成
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 入力フォルダー内のすべての画像を処理
for file_path in glob.glob(os.path.join(input_folder, '*.png')) + glob.glob(os.path.join(input_folder, '*.jpg')):
    filename = os.path.basename(file_path)
    output_path = os.path.join(output_folder, f"{filename}")

    # 画像を反時計回りに90度回転して保存
    rotate_image(file_path, output_path)
