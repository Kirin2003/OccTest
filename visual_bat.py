import os
import subprocess



base_path = "visual/SurroundOcc"

# 获取所有子文件夹
subfolders = [f.name for f in os.scandir(base_path) if f.is_dir()]

# 遍历每个子文件夹
for folder in subfolders:

    # 构建文件路径
    ori_path = os.path.join("visual", "SurroundOcc", folder, "ori", "pred.npy")
    ori_output = os.path.join("visual", "SurroundOcc", folder, "ori", "pred.png")
    trans_pred_path = os.path.join("visual", "SurroundOcc", folder, "trans", "pred.npy")
    trans_output = os.path.join("visual", "SurroundOcc", folder, "trans", "pred.png")
    occ_ori_command = f"python visual.py --input {ori_path} --output {ori_output}"
    occ_trans_command = f"python visual.py --input {trans_pred_path} --output {trans_output}"
    print(occ_ori_command)
    print(occ_trans_command)
    subprocess.run(occ_ori_command, shell=True, check=True)
    subprocess.run(occ_trans_command, shell=True, check=True)

print("Processing complete.")