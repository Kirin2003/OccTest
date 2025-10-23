"""
通过将小图案贴到原图中，生成新的图片
"""
import os
os.environ["HF_ENDPOINT"]="https://hf-mirror.com"
# import requests
# import torch
from PIL import Image
# from transformers import AutoImageProcessor, Mask2FormerForUniversalSegmentation
# import numpy as np
# import matplotlib.pyplot as plt
# from skimage.measure import label, regionprops

import shutil


def insert(image_path, small_image_path, paste_pos, output_path, scale = 1.0):
    image = Image.open(image_path)

    small_image = Image.open(small_image_path)

    # 计算缩放后的新尺寸
    # new_width = int(small_image.width * scale)
    # new_height = int(small_image.height * scale)

    # 缩放 small_image
    # resized_small = small_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    # 将小图案的左上角贴到大图片的paste_pos上
    # image.paste(small_image, paste_pos, mask=small_image)
    # 将小图案的右下角贴到大图片的paste_pos上
    # image.paste(resized_small, (paste_pos[0] - resized_small.width, paste_pos[1] - resized_small.height), mask=resized_small)
    image.paste(small_image, paste_pos, mask=small_image)
    image.save(output_path)

if __name__ == '__main__':
    scale = '08'
    folder = f'sample_{scale}'
    image_path = f'test/{folder}/ori/6/000350.jpg'
    small_image_path = '3Dcar80.png'
    paste_pos = (650, 550)
    output_path = f'test_size/{scale}.jpg'
    insert(image_path, small_image_path, paste_pos, output_path)

    dst = f'test/{folder}/trans/6/000350.jpg'
    shutil.copy(output_path, dst)