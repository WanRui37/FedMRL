import os
import random
import shutil
import numpy as np
import argparse

def main():
    # 设置命令行参数
    parser = argparse.ArgumentParser(description='Generate non-IID datasets for federated learning')
    parser.add_argument('--data_folder', type=str, required=True,
                       help='Path to the original dataset directory')
    parser.add_argument('--output_folder', type=str, required=True,
                       help='Output directory for non-IID datasets')
    parser.add_argument('--num_clients', type=int, default=4,
                       help='Number of clients (default: 4)')
    parser.add_argument('--num_shards_per_class', type=int, default=200,
                       help='Number of shards per class (default: 200)')
    parser.add_argument('--eta', type=float, default=1.0,
                       help='Non-IID degree parameter (0.0-1.0, default: 1.0)')
    parser.add_argument('--num_samples_per_shard', type=int, default=5,
                       help='Number of samples per shard (default: 5)')
    parser.add_argument('--seed', type=int, default=42,
                       help='Random seed for reproducibility (default: 42)')
    
    args = parser.parse_args()
    
    # 设置随机种子
    random.seed(args.seed)
    np.random.seed(args.seed)
    
    # 使用参数
    data_folder = args.data_folder
    output_folder = args.output_folder
    num_clients = args.num_clients
    num_shards_per_class = args.num_shards_per_class
    eta = args.eta
    num_samples_per_shard = args.num_samples_per_shard
    
    # 确保输出文件夹存在
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # 列出子文件夹（类别）
    subfolders = sorted(os.listdir(data_folder))

    # 为每个子文件夹分配类别标签
    class_labels = {subfolder: i for i, subfolder in enumerate(subfolders)}

    # 从源复制文件到目标
    def copy_files(source, destination):
        if not os.path.exists(destination):
            os.makedirs(destination)
        for file in os.listdir(source):
            shutil.copy(os.path.join(source, file), destination)

    print(f"Generating non-IID datasets for {num_clients} clients")
    print(f"Data folder: {data_folder}")
    print(f"Output folder: {output_folder}")
    print(f"Eta parameter: {eta} (Non-IID degree)")
    print(f"Classes: {subfolders}")

    # 为每个客户端生成非IID本地数据集
    for i in range(num_clients):
        client_folder = os.path.join(output_folder, f"client_{i+1}")
        if not os.path.exists(client_folder):
            os.makedirs(client_folder)
        
        print(f"Processing client {i+1}/{num_clients}...")
        
        for subfolder in subfolders:
            class_folder = os.path.join(data_folder, subfolder)
            class_files = os.listdir(class_folder)
            
            # 打乱文件以确保随机性
            random.shuffle(class_files)
            
            # 确定此类别的分片数量
            num_shards = min(num_shards_per_class, len(class_files))
            
            # 为此类别创建本地数据集目录
            local_dataset_folder = os.path.join(client_folder, subfolder)
            os.makedirs(local_dataset_folder, exist_ok=True)
            
            # 为此类别生成本地数据集
            for shard in range(num_shards):
                if random.random() < eta:
                    # 以概率eta从当前类别分片中抽取样本
                    shard_samples = random.sample(class_files, num_samples_per_shard)
                else:
                    # 基于正态分布从其他类别分片中抽取样本
                    other_class_files = np.random.choice(class_files, size=num_samples_per_shard, replace=False)
                    shard_samples = random.choices(other_class_files, k=num_samples_per_shard)
                
                # 将选定的文件复制到本地数据集文件夹
                for sample in shard_samples:
                    shutil.copy(os.path.join(class_folder, sample), local_dataset_folder)

    print("Non-IID dataset generation completed!")

if __name__ == "__main__":
    main()