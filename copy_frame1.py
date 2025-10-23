import os
import shutil

current = ""
source_dir_list = [ "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT"]
# source_dir = "CAM_FRONT"
# target_dir = "CAM_FRONT_frame1"

for source_dir in source_dir_list:
    target_dir = source_dir + "_frame1"

    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    for filename in os.listdir(source_dir):
        file_path = os.path.join(source_dir, filename)
        if os.path.isfile(file_path):
            name_part = filename[5:24]
            
            if name_part != current:
                current = name_part
                target_path = os.path.join(target_dir, filename)
                shutil.copy2(file_path, target_path)