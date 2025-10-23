import numpy as np
import pandas as pd

# pred_3d和gt_3d的形状是(B,X,Y,Z),其中B为批大小，X,Y,Z为体素索引
def calculate_iou(pred_3d, gt_3d):

    # # 获取网格尺寸（假设已知，或者可以计算）
    # x_max, y_max, z_max = voxels_pred[:, 0].max() + 1, voxels_pred[:, 1].max() + 1, voxels_pred[:, 2].max() + 1
    #
    # # 初始化 3D 数组（默认填充 0，表示空）
    # pred_3d = np.zeros((x_max, y_max, z_max), dtype=np.uint8)
    # gt_3d = np.zeros((x_max, y_max, z_max), dtype=np.uint8)
    #
    # # 填充数据
    # pred_3d[voxels_pred[:, 0], voxels_pred[:, 1], voxels_pred[:, 2]] = voxels_pred[:, 3]
    # gt_3d[voxels_gt[:, 0], voxels_gt[:, 1], voxels_gt[:, 2]] = voxels_gt[:, 3]

    # 获取所有类别（排除 0，即空体素）
    classes = np.unique(gt_3d)
    classes = classes[classes != 0]  # 去掉背景类

    class_ious = {}

    for cls in classes:
        pred_mask = (pred_3d == cls)
        gt_mask = (gt_3d == cls)

        intersection = (pred_mask & gt_mask).sum()
        union = (pred_mask | gt_mask).sum()

        iou = intersection / union if union > 0 else 0.0
        class_ious[cls] = iou

    print("Per-Class IoU:", class_ious)

    return class_ious

def export_to_excel(class_ious):
    # 将字典转为 DataFrame（键作为列名，值作为行数据）
    df = pd.DataFrame([class_ious])  # 注意：这里用 [dict] 使其成为一行

    # 保存到 Excel
    df.to_excel("/Data2/hxq/OccTest/class_iou_scores.xlsx", index=False)

if __name__ == '__main__':
    folder = 'sample'
    voxels_pred = np.load(f'visual/SurroundOcc/{folder}/trans/pred_voxel.npy')
    voxels_gt = np.load(f'visual/SurroundOcc/{folder}/ori/pred_voxel.npy')
    # print('voxels_pred.shape', voxels_pred.shape)
    class_ious = calculate_iou(voxels_pred, voxels_gt)
    # export_to_excel(class_ious)