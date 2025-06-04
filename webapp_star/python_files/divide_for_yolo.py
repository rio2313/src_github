import os
import shutil
import random

def create_directory_structure(base_path):
    # Starディレクトリを作成
    star_path = os.path.join(base_path, 'Star')
    os.makedirs(star_path, exist_ok=True)

    # trainとtestディレクトリを作成
    train_path = os.path.join(star_path, 'train')
    test_path = os.path.join(star_path, 'test')
    os.makedirs(train_path, exist_ok=True)
    os.makedirs(test_path, exist_ok=True)

    # trainとtest内にimagesとlabelsディレクトリを作成
    train_images_path = os.path.join(train_path, 'images')
    train_labels_path = os.path.join(train_path, 'labels')
    test_images_path = os.path.join(test_path, 'images')
    test_labels_path = os.path.join(test_path, 'labels')

    os.makedirs(train_images_path, exist_ok=True)
    os.makedirs(train_labels_path, exist_ok=True)
    os.makedirs(test_images_path, exist_ok=True)
    os.makedirs(test_labels_path, exist_ok=True)

    return train_images_path, train_labels_path, test_images_path, test_labels_path

def copy_files(source_path, dest_images_path, dest_labels_path, file_list):
    for file_name in file_list:
        # jpgファイルをimagesディレクトリにコピー
        shutil.copy(os.path.join(source_path, 'images', file_name + '.jpg'), dest_images_path)

        # 対応するtxtファイルをlabelsディレクトリにコピー
        shutil.copy(os.path.join(source_path, 'labels', file_name + '.txt'), dest_labels_path)

def split_train_test(file_list, train_percentage=80):
    random.shuffle(file_list)
    split_index = int(len(file_list) * train_percentage / 100)
    train_files = file_list[:split_index]
    test_files = file_list[split_index:]
    return train_files, test_files

if __name__ == '__main__':
    # もとのデータセットのパス
    original_image_path = '/TS5410D7B5/share/01_terashita/Star_original'
    original_annotation_path = '/TS5410D7B5/share/01_terashita/Star_annotated_yolo'

    # 新しいデータセットのベースパス
    dest_path = '/TS5410D7B5/share/01_terashita'

    splitting_percentage = 80  # この値を必要に応じて変更してください

    # すべてのjpgファイルをリストアップ（対応するtxtファイルがあると仮定）
    all_files = [file_name.split('.')[0] for file_name in os.listdir(original_image_path) if file_name.endswith('.jpg')]

    # 新しいディレクトリ構造を作成
    train_images, train_labels, test_images, test_labels = create_directory_structure(dest_path)

    # ファイルをtrainとtestに分割
    train_files, test_files = split_train_test(all_files, splitting_percentage)

    # ファイルを新しい構造にコピー
    copy_files(original_image_path, train_images, train_labels, train_files)
    copy_files(original_image_path, test_images, test_labels, test_files)

    print("データが正常に分割およびコピーされました。")
