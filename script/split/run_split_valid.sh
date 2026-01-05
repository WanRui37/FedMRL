#!/bin/bash
python split_dataset.py \
    --img_dir "/mnt/data/FedMRL/ISIC2018/ISIC2018_Task3_Validation_Input" \
    --csv_path "/mnt/data/FedMRL/ISIC2018/ISIC2018_Task3_Validation_GroundTruth/ISIC2018_Task3_Validation_GroundTruth.csv" \
    --out_root "/mnt/data/FedMRL/ISIC2018/isic2018_by_folder/valid" \
    --lowercase