import os
import shutil
import pandas as pd
import argparse

def main():
    # 设置命令行参数
    parser = argparse.ArgumentParser(description='Split dataset into class folders')
    parser.add_argument('--img_dir', type=str, required=True, 
                       help='Path to the image directory')
    parser.add_argument('--csv_path', type=str, required=True,
                       help='Path to the CSV file with labels')
    parser.add_argument('--out_root', type=str, required=True,
                       help='Output root directory for split dataset')
    parser.add_argument('--id_col', type=str, default=None,
                       help='Name of the image ID column (default: first column)')
    parser.add_argument('--lowercase', action='store_true',
                       help='Convert class names to lowercase')
    
    args = parser.parse_args()
    
    # 使用参数
    img_dir = args.img_dir
    csv_path = args.csv_path
    out_root = args.out_root

    os.makedirs(out_root, exist_ok=True)

    df = pd.read_csv(csv_path)

    # 确定ID列和类别列
    if args.id_col:
        id_col = args.id_col
        class_cols = [col for col in df.columns if col != id_col]
    else:
        id_col = df.columns[0]
        class_cols = list(df.columns[1:])  # 7个类别列

    print("ID col:", id_col)
    print("Classes:", class_cols)

    for _, row in df.iterrows():
        img_id = row[id_col]
        # 找 one-hot=1 的类别（每行应当只有一个 1）
        cls = row[class_cols].astype(int).idxmax()
        
        # 是否转换为小写
        if args.lowercase:
            cls = cls.lower()

        src = os.path.join(img_dir, img_id + ".jpg")
        if not os.path.exists(src):
            # 有些版本可能是 .png
            src = os.path.join(img_dir, img_id + ".png")

        dst_dir = os.path.join(out_root, cls)
        os.makedirs(dst_dir, exist_ok=True)

        if os.path.exists(src):
            shutil.copy2(src, os.path.join(dst_dir, os.path.basename(src)))
        else:
            print("Missing:", img_id)

if __name__ == "__main__":
    main()