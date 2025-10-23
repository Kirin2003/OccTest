"""
针对NuScenes v1.0-mini的数据，生成SurroundOcc需要的配置文件
"""
import pickle
from nuscenes.nuscenes import NuScenes
import numpy as np
from scipy.spatial.transform import Rotation
import os
import json

nusc = NuScenes(version='v1.0-mini', dataroot=r'D:\ChromeDownload\v1.0-mini', verbose=False)

pkl_path = './test/inference_infos.pkl'
json_path = './test/inference_infos.json'

"""metadata""" 
version = 'v1.0-mini'
metadata = dict(version=version)

""" infos """
def get_cams_info(sample, path_prefix):
    cams = {}
    for sensor in ["CAM_FRONT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"]:
        cam_data = nusc.get('sample_data', sample['data'][sensor])
        calib_sensor = nusc.get('calibrated_sensor', cam_data['calibrated_sensor_token'])
        cam_intrinsic = np.array(calib_sensor['camera_intrinsic'])  # 内参
        quaternion  = calib_sensor['rotation']     # 四元数
        lidar2cam_rotation = Rotation.from_quat(quaternion ).as_matrix() # 旋转矩阵（3x3）
        lidar2cam_translation = calib_sensor['translation']  # 平移向量（3x1）
        lidar2cam = np.zeros((4, 4))
        lidar2cam[:3, :3] = np.array(lidar2cam_rotation)
        lidar2cam[:3, 3] = np.array(lidar2cam_translation)
        lidar2cam[3][3] = 1
        # lidar2cam = lidar2cam.tolist()
        filename = os.path.basename(cam_data['filename'] )
        data_path = path_prefix + filename
        sensor_info = dict(data_path=data_path, cam_intrinsic=cam_intrinsic, lidar2cam=lidar2cam)
        cams[sensor] = sensor_info
    return cams

infos = []
folder_path = "./test"
subfolders = [entry.name for entry in os.scandir(folder_path) if entry.is_dir()]
num_subfolders = len(subfolders)
for i in range(num_subfolders):
    ori_occ_path = './visual_dir/'+str(i)+'/ori.npy'
    trans_occ_path = './visial_dir/'+str(i)+'/trans.npy'
    timestamp = i
    # camera infos
    scene = nusc.scene[3]
    first_sample_token = scene['first_sample_token']
    sample = nusc.get('sample', first_sample_token)

    ori_cams = get_cams_info(sample, './test/'+str(i)+'/ori/')
    trans_cams = get_cams_info(sample, './test/'+str(i)+'/trans/')

    infos.append([dict(occ_path=ori_occ_path, timestamp=0, cams=ori_cams), dict(occ_path=trans_occ_path, timestamp=1, cams=trans_cams)])

data = dict(metadata=metadata, infos=infos)
with open(json_path, 'wb') as f:
    json.dump(data, f)

with open(pkl_path, 'wb') as f:
    pickle.dump(data, f)
