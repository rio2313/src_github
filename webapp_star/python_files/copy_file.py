import os
import shutil
from random import shuffle

def split_and_copy_tfrecords(source_folder, train_folder, test_folder, split_ratio=0.75):
    # フォルダが存在しない場合は作成する
    if not os.path.exists(train_folder):
        os.makedirs(train_folder)
    if not os.path.exists(test_folder):
        os.makedirs(test_folder)

    # フォルダ内のtfrecordファイルのリストを取得
    tfrecord_files = [f for f in os.listdir(source_folder) if f.endswith(".tfrecord")]

    # ファイルのシャッフル
    shuffle(tfrecord_files)

    # ファイルの分割
    split_index = int(len(tfrecord_files) * split_ratio)
    train_files = tfrecord_files[:split_index]
    test_files = tfrecord_files[split_index:]

    # ファイルのコピー
    for file in train_files:
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(train_folder, file)
        shutil.copy(source_path, destination_path)

    for file in test_files:
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(test_folder, file)
        shutil.copy(source_path, destination_path)

# 使用例
source_folder = "\\TS5410D7B5\share\01_terashita\Star_annotated\星の画像のアノテーション-TFRecords-export"
train_folder = "\\TS5410D7B5\share\01_terashita\Star_divided\\train_data"
test_folder = "\\TS5410D7B5\share\01_terashita\Star_divided\\test_data"
split_ratio = 0.75

split_and_copy_tfrecords(source_folder, train_folder, test_folder, split_ratio)
