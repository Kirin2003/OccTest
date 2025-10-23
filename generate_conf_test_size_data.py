"""
针对样例数据，生成SurroundOcc需要的配置文件
样例数据给了若干个时间帧的六视角图像，我只取了第一个时间帧
并对第一个时间帧中的六视角图像中的一张图片做变换，实现蜕变测试
"""
import copy
import json
import pickle
import numpy as np

folder = 'sample_10'

pkl_path = f'./test/{folder}/inference_infos.pkl'
json_path = f'./test/{folder}/inference_infos.json'

""" 从官方给的inference_infos中获取信息 """
with open(f'./test/{folder}/sample_inference_infos.pkl', 'rb') as f:
    sample_info = pickle.load(f)

metadata = sample_info['metadata']
# 嵌套dict的深拷贝
info_ori = copy.deepcopy(sample_info['infos'][0])
info_trans = copy.deepcopy(sample_info['infos'][0])

# 修改info_ori中的路径
info_ori['occ_path'] = f'/Data2/hxq/OccTest/visual/SurroundOcc/{folder}/ori'
cams_info_ori = info_ori['cams']
for sensor in ["CAM_FRONT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"]:
    cam = cams_info_ori[sensor]
    cam['data_path'] = cam['data_path'].replace("./in_the_wild/clip", f"/Data2/hxq/OccTest/test/{folder}/ori")

# 同理修改info_trans中的路径
info_trans['occ_path'] = f'/Data2/hxq/OccTest/visual/SurroundOcc/{folder}/trans'
cams_info_trans = info_trans['cams']
for sensor in ["CAM_FRONT", "CAM_BACK", "CAM_BACK_LEFT", "CAM_BACK_RIGHT", "CAM_FRONT_LEFT", "CAM_FRONT_RIGHT"]:
    cam = cams_info_trans[sensor]
    cam['data_path'] = cam['data_path'].replace("./in_the_wild/clip",f"/Data2/hxq/OccTest/test/{folder}/trans")

infos = [info_ori, info_trans]



inference_info = {'metadata': metadata, 'infos': infos}

with open(pkl_path, 'wb') as f:
    pickle.dump(inference_info, f)

"""inference_info中包含ndarray，不是原生可序列化的类型
   使用自定义序列化函数，把ndarray转成list类型，就可以序列化了"""
def serialize(obj):
    if isinstance(obj, np.ndarray):
        return {'__ndarray__': obj.tolist()}
    raise TypeError(f"Object of type {type(obj)} is not serializable")

with open(json_path, 'w') as f:
    json.dump(inference_info, f, default=serialize, indent=4)