import pickle

pkl_path = "/Data3/hxq/SurroundOcc/data/inference_infos.pkl"
with open(pkl_path, "rb") as f:
    data = pickle.load(f)
print(data.keys())
print(data['metadata'])
print(len(data['infos']))
print(data['infos'][0])