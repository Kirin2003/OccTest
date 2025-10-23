import shutil

if __name__ == '__main__':
    folder = 'sample_10'
    src1 = f'./test/{folder}/inference_infos.pkl'
    dst1 = '../SurroundOcc/data/inference_infos.pkl'
    shutil.copy(src1,  dst1)

    src2 = f'./test/{folder}/inference_infos.json'
    dst2 = '../SurroundOcc/data/inference_infos.json'
    shutil.copy(src2, dst2)