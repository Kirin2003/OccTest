import mmcv
from nuscenes.nuscenes import NuScenes
import numpy as np

nusc = NuScenes(version='v1.0-mini', dataroot=r'D:\ChromeDownload\v1.0-mini', verbose=False)

pkl_path = './test1/ori/inference_infos.pkl'

"""metadata"""
version = 'v1.0-mini'
metadata = dict(version=version)

""" infos """
occ_path = './visual_dir/ori/0.npy'
timestamp = 0
# camera infos
scene = nusc.scene[1]
first_sample_token = scene['first_sample_token']
sample = nusc.get('sample', first_sample_token)
cams = {}
for sensor in ["CAM_FRONT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"]:
    cam_data = nusc.get('sample_data', sample['data'][sensor])
    calib_sensor = nusc.get('calibrated_sensor', cam_data['calibrated_sensor_token'])
    cam_intrinsic = calib_sensor['camera_intrinsic']  # 内参
    lidar2cam_rotation = calib_sensor['rotation']     # 旋转矩阵（3x3）
    lidar2cam_translation = calib_sensor['translation']  # 平移向量（3x1）
    lidar2cam = np.eye(4)
    lidar2cam[:3, :3] = np.array(lidar2cam_rotation)
    lidar2cam[:3, 3] = np.array(lidar2cam_translation)
    lidar2cam = lidar2cam.tolist()
    data_path = cam_data['filename']
    sensor_info = dict(data_path=data_path, cam_intrinsic=cam_intrinsic, lidar2cam=lidar2cam)
    cams[sensor] = sensor_info
infos = dict(occ_path=occ_path, timestamp=timestamp, cams=cams)

data = dict(metadata=metadata, infos=infos)
print(data)
mmcv.dump(data, pkl_path)