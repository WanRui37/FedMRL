#!/bin/bash
python non_iid_data_preparation.py \
    --data_folder "/mnt/data/FedMRL/ISIC2018/isic2018_by_folder/train" \
    --output_folder "isic_alpha_1.0" \
    --num_clients 4 \
    --eta 1.0 \
    --num_shards_per_class 200 \
    --num_samples_per_shard 5 \
    --seed 42