from nuscenes.nuscenes import NuScenes

nusc = NuScenes(version='v1.0-mini', dataroot=r'D:\ChromeDownload\v1.0-mini', verbose=False)

def list_scene_names_and_fig_names():
    print(f"场景数:{len(nusc.scene)}")
    for i in range(len(nusc.scene)):
        scene = nusc.scene[i]
        print(f"场景名:{scene['name']}")
        first_sample_token = scene['first_sample_token']
        sample = nusc.get('sample', first_sample_token)
        cam_data_token = sample['data']['CAM_FRONT']
        cam_data = nusc.get('sample_data', cam_data_token)
        print(f"CAM_FRONT 图片名: {cam_data['filename']}")
        print(f"时间戳: {cam_data['timestamp']}\n")

def list_sample_names(scene):
    first_sample_token = scene['first_sample_token']
    sample = nusc.get('sample', first_sample_token)
    for sensor in ["CAM_FRONT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"]:
        cam_data = nusc.get('sample_data', sample['data'][sensor])
        print(f"{sensor} 图片名: {cam_data['filename']}")

list_scene_names_and_fig_names()
# list_sample_names(nusc.scene[1])